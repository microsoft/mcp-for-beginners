# بطاقة الترحيل إلى Rust

> يستهدف هذا الدرس [مواصفة MCP لعام 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل نظير MCP مكتوب بـ Rust من مراجعة 2025-11-25 إلى
2026-07-28 باستخدام SDK الرسمي، `rmcp` 3.12.1. وتغطي كيفية اختيار العميل
مراجعة، وأنواع الاستجابة الواعية بـ MRTR، ومكان وجود حالة
الخادم. ولا تتضمن تمارين للامتدادات.

تشير روابط المصدر إلى
[`rmcp-v3.12.1` الوسم](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
المسارات نسبية إلى `crates/rmcp/src`.

## اختر نقطة الدخول

- **العميل.** `ServiceExt::serve` لا يزال يستخدم `initialize`
  المصافحة القديمة (`service/client.rs`، السطر 746). للتحدث بإصدار 2026-07-28، استدعِ
  `ClientServiceExt::serve_with_lifecycle` (السطر 768) مع
  `ClientLifecycleMode` (الأسطر 749–762). وتذكر
  [ملاحظات إصدار rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  أن العملاء «ينضمون إلى دورة الحياة هذه باستخدام `serve_with_lifecycle` و
  `ClientLifecycleMode::Discover` أو `Auto`".
- **الخادم.** أعِد الإصدارات التي تدعمها من
  `ServerHandler::supported_protocol_versions`. إذا لم تتضمن القائمة إصدارًا
  مع المصافحة، يرفض rmcp `initialize` باستخدام `-32022`
  (`service/server.rs`, `negotiate_protocol_version`، الأسطر 478–505). عبر
  HTTP، استخدم `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (الذي أُعيدت تسميته من `with_stateful_mode` في
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## كيف يختار Discover وAuto إصدارًا

يرسل كلا الوضعين `server/discover` أولًا، عبر `discover_startup`
(`service/client.rs`، الأسطر 1070–1190):

- يُسمّي `_meta` الطلب كل عنصر من `preferred_versions` بالتتابع.
  لا يُستخدم الإصدار في `ClientConfig::with_protocol_version` هنا.
- في وضع `DiscoverResult`، يختار rmcp أول إصدار مفضّل يدرجه
  الخادم (`select_protocol_version`، السطر 326). وإذا لم يتطابق أي إصدار، فإنه
  يعيد `NoCompatibleProtocolVersion` (السطر 1126). أما
  `preferred_versions` الفارغ فيعيد `NoPreferredProtocolVersion` (السطر 1083).
- في وضع `-32022`، يعيد rmcp المحاولة باستخدام الإصدار المفضّل التالي الذي
  `data.supported` تدرجه رسالة الخطأ، أو يعيد `NoCompatibleProtocolVersion`
  (السطر 1169).
- أما النجاح الذي ليس `DiscoverResult`، مثل `{}`، فيعيد
  `ExpectedInitResult` (السطر 1143). ولا ينتقل أي من الوضعين إلى إصدار احتياطي.
- يشير أي خطأ آخر مرتبط في JSON-RPC إلى أن النظير يستخدم الإصدار القديم (السطر 1187),
  باستثناء `-32021` و `-32020`فهما رفضان حديثان
  (`is_modern_rejection_code`، السطر 973). تُعاد أخطاء النقل، ولا
  تُعامل على أنها استخدام للإصدار القديم.
- عبر Streamable HTTP، يصبح رد 4xx على `server/discover` خطأً مرتبطًا في
  JSON-RPC. ويحتفظ rmcp بخطأ الخادم نفسه، أو ينشئ `-32600`
  لجسم فارغ أو نص عادي. ويبقى 401 و403 من أخطاء النقل
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  الأسطر 412–454).

لا تختلف الأوضاع إلا فيما يحدث بعد ذلك (`service/client.rs`,
الأسطر 886–964):

- **`Initialize`** لا يرسل مطلقًا `server/discover`. بل يجري `initialize`
  المصافحة باستخدام `ClientConfig` الإصدار.
- **`Discover { preferred_versions }`** يعيد خطأ النظير القديم:
  «لا يعود وضع Discover إلى إصدار أقدم» (السطر 902). وليس له مهلة مضمّنة،
  لذا يواصل الانتظار إذا ظل النظير صامتًا.
- **`Auto { preferred_versions, legacy_version }`** يجري `initialize` بعد ردّ
  قديم. وإذا فشل ذلك، يعيد `LegacyFallbackFailed` مع كلا
  الخطأين (الأسطر 924–937). كما يعود إلى إصدار أقدم إذا لم يردّ النظير خلال
  10 ثوانٍ (`DEFAULT_AUTO_DISCOVER_TIMEOUT`، السطر 764)، ثم يتجاهل رد Discover
  المتأخر (الأسطر 939–951). ويستخدم الرجوع إلى إصدار أقدم `initialize` إذا كان
  `legacy_version` هو، وإلا يستخدم `Some`الإصدار `ClientConfig` ، السطران 926–928 و941–943
  (الإصدار).

الافتراضي هو `ClientConfig` ، وهو `ProtocolVersion::LATEST`، الأسطر 156–159 و176
2026-07-28 (`model.rs`. لا تتضمن تلك المراجعة)مصافحة، لذا فإن
غير المثبّت `Auto` للإصدار الاحتياطي يرسل `initialize` مع
`"protocolVersion": "2026-07-28"`. ثبّته باستخدام
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`، السطر 201). ولا يمكن ضبط مهلة العشر ثوانٍ عبر
`serve_with_lifecycle` (السطر 862).

### قياس اختيار الإصدار

اختبرنا كل وضع مقابل النظائر المجمدة الخاصة بالدرس باستخدام `lifecycle`
المثال في
[حل Rust الأساسي عديم الحالة](../../17-stateless-core/solution/rust/README.md).
تستخدم الصفوف الخمسة الأولى `legacy_peer.py --discover-error <reply>`. أما صفوف HTTP
فتستخدم `http_peer.py --discover-status <status>`. والتاريخ هو المراجعة التي
أبلغ عنها النظير؛ وأي شيء آخر هو `peer_info().protocol_version` خطأ بدء التشغيل.
أعطى النتيجة نفسها مع إصدار مثبت أو بدونه `Auto` ردّ النظير
`legacy_version`.

| لا نتيجة بعد 20 ثانية | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 بعد 10 ثوانٍ | HTTP 400، جسم فارغ |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| خادم Rust 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| التثبيت مهم على السلك، لا في هذا الجدول. عند الرجوع إلى إصدار أقدم، يرسل | `-32022` | 2026-07-28 | 2026-07-28 |

غير المثبّت `Auto`
مع `initialize` ، بينما يرسل المثبّت `"protocolVersion": "2026-07-28"`2025-11-25. `Auto`
ما يعنيه هذا لعميلك:

يعود إلى إصدار أقدم عند أي خطأ يبدو أنه من الإصدار القديم، بما في ذلك

- `Auto` و `-32602` ، وكذلك عند بطء النظير. بعد بدء التشغيل، تحقّق من
  `-32000`وسجّل الرجوع إلى إصدار أقدم أو ارفضه.
  `peer_info().protocol_version` لا يعود إلى إصدار أقدم عند HTTP 401 أو 403، لذا لا يمكن لواجهة أمامية للمصادقة دفعه
- `Auto` إلى المصافحة القديمة.
  لا يعود مطلقًا إلى إصدار أقدم، لكنه لا ينتهي بمهلة عند صمت النظير.
- `Discover` أحِط
  داخل `serve_with_lifecycle` . ولا يمكن لعميل `tokio::time::timeout`.
- الوصول إلى خادم لا يدعم إلا 2026-07-28. `Initialize` يستخدم عميل HTTP الحالي المكتوب بـ Rust وضع Discover

## في الدرس 06 ويستدعي

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
باستخدام `serve_with_lifecycle` عبر
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
الأسطر 20–27 `StreamableHttpClientTransport` (. ويطبع الإصدار المحدد من)الأسطر 32 و40
. أما استدعاؤه `peer_info()` (في الأسطر 14–18)فلا يؤثر في
`with_protocol_version(V_2026_07_28)` اختيار Discover. (ولأنه لا يتضمن رجوعًا إلى إصدار أقدم، فإنه يفشل مع كل نظير قديم. وعند التعامل مع) ينتهي بخطأ
عند رد 400 فارغ، و

عند
`http_peer.py`401، و `-32600` عند 403. ويتحقق اختبار الدخان الخاص به من أن طلبات `AuthRequired` هي
، ثم `InsufficientScope` ، مع
لكل طلب، ومن عدم وجود `server/discover`, `tools/list`الأنواع من جانب الخادم الواعية بـ MRTR `tools/call`يعيد الخادم
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`، لا `_meta`يعيد
`Mcp-Session-Id`.

## إصدار الخادم

- **يُعيد.** `ServerHandler::call_tool` ، وليس `CallToolResponse`، السطر 639
  `CallToolResult` (`handler/server.rs`و). `get_prompt` يُعيدان
  `read_resource` و `GetPromptResponse` ، السطران 511 و553 `ReadResourceResponse`
  (هو). `CallToolResponse` ، أو `Complete`, `InputRequired`، الأسطر 105–113
  `Task` (`model/mrtr.rs`، ويحوّل باستخدام)السطر 115 `CallToolResult` . يرسل rmcp
  `.into()` (فقط إلى نظائر 2026-07-28)، الأسطر 86–113 `input_required` يجيب العميل
  (`handler/server.rs`جولات).
- **من خلال.** `RunningService::call_tool` ، بحد أقصى `input_required` ، ثم
  يعيد استجابة نهائية `ClientHandler`، السطر 2417؛ `DEFAULT_MRTR_MAX_ROUNDS` (10)، السطر 53
  يرسل جولة واحدة ويعامل ردّ MRTR أو المهمة على أنه غير متوقع `CallToolResult` (`service/client.rs`السطر 1832
  `model/mrtr.rs`. لفحص الرد الخام، استخدم). `Peer::call_tool` السطر 1583
  يعيد خادم الدرس 17 (النتائج فقط. ولا يختبر)أو
  `call_tool_once` (أبقِ الحالة خارج معالج الطلبات لكل طلب).

تقول ملاحظات إصدار rmcp-v3.0.0: «ينشئ RMCP معالجًا جديدًا لكل `Complete` طلب، لذا يجب أن تكون الحالة المستمرة خارج المعالج». وتضيف
`InputRequired` الوثائق أن طلبات 2026-07-28 «تُخدَم دائمًا بلا حالة» بغض النظر عن إعداد جلسة الإصدار القديم `Task`.

## ، الأسطر 227–230

يحتفظ خادم الدرس 17 بسلاله في
ويستنسخها إلى كل معالج في مصنع الخدمة
`StreamableHttpServerConfig` داخل
يرتبط كل مقبض بالمتصل الذي أنشأه، لذا يحتفظ العميل الذي ينتقل
(`transport/streamable_http_server/tower.rs`بين النسخ المتماثلة بسَلّته، ولا يستطيع المتصلون الآخرون استخدامها.).

المستوى والامتدادات `Store` (يصنّف Rust ضمن المستوى 1 في
`Arc<Mutex<HashMap>>`) قائمة SDK
(`replica_app` تذكر
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

صفحة مستويات SDK
أن SDK من المستوى 1 «تنفذ كل ميزة غير تجريبية»، وأن «امتدادات البروتوكول

## مثل Tasks وMCP Apps

ليست مطلوبة لأي [مستوى». يتضمن rmcp 3.12.1 أنواعًا لامتداد](https://modelcontextprotocol.io/docs/sdk).
، لكن هذا الدرس لا يختبرها. لا تدّعِ دعم Rust للامتدادات [استنادًا إلى هذه البطاقة.](https://modelcontextprotocol.io/community/sdk-tiers)
نفّذ تمرين النظير القديم
يُشغّل (تمرين النظير القديم لـ Rust) اختبارات النظير القديم
والنظير الحديث للدرس مقابل نظائر Python المجمدة. ومن `io.modelcontextprotocol/tasks`
شغّل
وتوقع نجاح 13 اختبارًا في أربعة ملفات تنفيذية.

## تؤكد الاختبارات جدول الاختيار المقاس وتضيف ما يلي:

يعيد خطأ النظير القديم بعد إرسال [فقط، لذا لا يعود بصمت إلى إصدار أقدم.](../solution/rust/README.md) يعمل باختبارات
من/، شغّل
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`ويتوقع نجاح 13 اختبارًا في أربعة ملفات تنفيذية.
`cargo test --locked` تؤكد الاختبارات جدول الاختيار المقاس وتضيف:

يعيد خطأ النظير القديم بعد إرسال

- **`Discover`** فقط، لذا لا يعود بصمت إلى إصدار أقدم.
  `server/discover`—
- **`Auto`** يرسل `initialize` ويختار 2025-11-25 لـ `-32601`,
  `-32602`, `-32000`، واستجابة HTTP 400 فارغة، وصمتًا لمدة 10 ثوانٍ. كما أنه
  يلجأ إلى `-32010` من المسبار. وبالنسبة إلى نظير حديث صارم، فإن ذلك
  ينتهي بـ `LegacyFallbackFailed` مع كلا الخطأين.
- بعد `Auto` اللجوء إلى `initialize` ليس له مهلة زمنية، لذا أَحِط بدء التشغيل بـ
  `tokio::time::timeout` في كلا الوضعين.
- لا يتحقق rmcp `structuredContent` مقارنةً بـ `outputSchema` على
  العميل، لذا فإن `try_tool` التمرين يفعل ذلك.

## شغّل فحص التكافؤ

استخدم Rust 1.100.1 وPython 3.13.17 مع `mcp==2.3.0`. من
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

المتوقع:

- **Cargo:** `4 passed` (اختبارات الوحدة) و `2 passed` (`tests/wire.rs`).
- **اختبار البروتوكول:** `Ran 5 tests` و `OK`.
- **اختبار سجلّ التبادل:** `Ran 1 test` و `OK`. يعيد الاختبار تنفيذ الخطوات التسع كلها
  من سجلّ الاتصال المشترك.

لإعادة إنتاج صف من جدول الاختيار، شغّل `lifecycle` المثال باستخدام وضع
وضع (`initialize`, `discover`, `auto`، أو `auto-pinned`) ومع نظير:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

المتوقع `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. مع
`discover`، توقّع `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ورمز خروج 1. تختلف المدد الزمنية.

لنظير HTTP، ابدأ `http_peer.py` في نافذة طرفية واحدة. وسيطبع
`Serving http://127.0.0.1:<port>/mcp`. وفي نافذة طرفية ثانية، مرّر عنوان URL هذا:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

لتشغيل اختبار الدخان للعميل في الدرس 06، من
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

المتوقع `1 passed` من `tests/smoke.rs`.

تغطي هذه الفحوص الاكتشاف، وغلاف الطلب لكل طلب وأخطاء الإصدار،
وتلميحات التخزين المؤقت مع ترتيب أدوات ثابت، ومقبضًا مرتبطًا بالمتصل عبر نسختين متماثلتين،
واختيار دورة الحياة مقابل نظراء مجمّدين. لكنها لا تغطي
MRTR `input_required` جولات، `subscriptions/listen`، أو الموارد، أو أي
امتداد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->