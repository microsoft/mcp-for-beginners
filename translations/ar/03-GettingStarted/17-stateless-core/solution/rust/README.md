# نواة عديمة الحالة بلغة Rust

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعلّم الاكتشاف والبيانات الوصفية لكل استدعاء والمقابض الصريحة، و
التفويض باستخدام حزمة Rust SDK الرسمية (`rmcp`). اقرأ
[الدرس والتحذير بشأن الهويات المحلية فقط](../../README.md) قبل تشغيل وضع HTTP
. يضم هذا المنفذ الأدوات نفسها وسلوك النقل والاختبارات نفسها الموجودة في حلول Python و
TypeScript وC# .

## المتطلبات الأساسية والإعداد

استخدم Rust 1.100.1 (إصدار 2024، `rust-version = "1.100"`). وتثبّت الحزمة
`rmcp = "=3.12.1"`; `Cargo.lock` في المستودع، لذا مرّر دائمًا `--locked`. في
هذا المجلد:

```powershell
cargo build --locked
```

أنشئ البناء قبل تشغيل العميل: فهو يبدأ الملف التنفيذي الشقيق `server` من
المجلد نفسه. يلزم Python 3.13.17 مع `target` لـ `mcp==2.3.0` اختبارات البروتوكول المشتركة في
فقط [تحقّق](#verify).

## شغّل

```powershell
cargo run --locked --quiet --bin client
```

الناتج المتوقع:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

بالنسبة إلى HTTP، أبقِ هذا الخادم قيد التشغيل. يطبع
`{"url":"http://127.0.0.1:8017/mcp"}`؛ مرّر `--port 0` لمنفذ مؤقت.

```powershell
cargo run --locked --quiet --bin server -- --http
```

في نافذة طرفية أخرى:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

توقّع الأسطر نفسها، باستثناء أن `Created on A; continued on B` (الترتيب قد يكون
معكوسًا). أوقف الخادم باستخدام Ctrl+C.

## تحقّق

شغّل هذه الأوامر من هذا المجلد بعد `cargo build --locked`. على macOS أو Linux،
استخدم `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

توقّع `4 passed` (الوحدات) و `2 passed` (`tests/wire.rs`) من Cargo، وخمسة
اختبارات بروتوكول ناجحة، واختبار نصّ محادثة ناجحًا واحدًا، (وتسع خطوات نقل)، و
أداتين مدرجتين. تحتوي النتيجة على `tools/call` نتيجة `basket_id` و
`"replica": "stdio"`.

وجّه أدوات اختبار Python إلى الملف التنفيذي المبني، لا إلى `cargo run`. تنتظر كل أداة اختبار
15 ثانية لكل رد، ويُحتسب وقت `cargo run` الترجمة البرمجية الباردة ضمن
مدة الانتظار تلك.

## ما الذي تفعله rmcp وما الذي لا تفعله هنا

توفّر rmcp 3.12.1، دون أي تعليمات برمجية إضافية في هذا المثال:

- `server/discover` وفحوصات `_meta` لكل طلب. وتُرجع النسخة غير المدعومة
  ؛ بينما تُرجع البيانات الوصفية المفقودة `-32022`، وحقول تلميح التخزين المؤقت، و `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`التحقق من الترويسة `Mcp-Method`/`Mcp-Name`
  دورة حياة العميل والبيانات الوصفية لكل طلب وجولات MRTR في (`-32020`).
- والترويسات القياسية لـ HTTP.
  `RunningService::call_tool`عناوين Loopback
- وفحوصات `Host` ؛ ولا تُقبل إلا `Origin` و `localhost` الأصول `127.0.0.1` التي تستخدم HTTP.
  ينفّذ هذا المثال:

ترتيب الأدوات

- **ترتّب الأدوات حسب الاسم.** `ToolRouter::list_all()` ، لذا
  (`handler/server/router/tool.rs`)مكتوب يدويًا للحفاظ على ترتيب `list_tools` قبل
  `create_basket` . ويضبط `add_document`و `ttlMs: 0` الاختبار المتعمّد
  `cacheScope: "private"`.
- **الاستقصائي `1900-01-01` عبر STDIO، يتجاوز العميل.** لطلب واحد باستخدام
  `_meta` . وعبر HTTP، `PeerRequestOptions::with_meta`يرسل POST خامًا: يضيف ناقل SDK
  فقط عند استخدام `Mcp-Method` الإصدار 2026-07-28 أو أحدث
  الهويات والنسخ المتماثلة والبوابة (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **يفرض البرنامج الوسيط في axum.** رموزًا تعليمية ولا يقبل إلا أصول Loopback. تنسخ rmcp طلب HTTP
  إلى سياق الطلب، ومن خلاله يتعرّف المعالج على المستدعي.
  `Parts` النسختان المتماثلتان والبوابة التي توزّع الطلبات بالتناوب مبنيتان باستخدام axum، لا rmcp.
  المقابض
- **المخزن والمقابض العشوائية ذات 24 بايتًا ومدة الانتهاء البالغة خمس دقائق و.** حدّ 100 سلة موجودة في
  ، ومشتركة عبر `Store`لا يكشف هذا المثال عن الموارد، لذا لا يتحقق مما إذا كان `Arc`.

يُرجع `resources/read`
لمورد مفقود. كما أنه لا يختبر نتائج MRTR أو `-32602` ، أو امتداد Tasks. تتضمن rmcp
`input_required` أنواعًا لها جميعًا، لكن هذا الدرس لا يتحقق منها. `subscriptions/listen`ملاحظات حول مجموعة أدوات Windows GNU
تحققنا باستخدام

### ، لأن مجموعة أدوات MSVC تتطلب

Visual Studio Build Tools. مع مجموعة أدوات GNU: `x86_64-pc-windows-gnu`يتطلب الاعتماد
، الذي يتطلب مُجمّعًا

- لا توفّره مجموعة أدوات Rust GNU. ويعمل `windows-link` الخاص بمجموعة الأدوات `dlltool`من مجلده الخاص، لا من
  (`as.exe`) ، لذا انسخ
  `dlltool` binutils `as` وDLLs الموجودة بجواره `PATH`إلى
  . فإعادة التشغيل `as.exe` (التي وضعت) فقط على
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`فشلت مع
  يفشل MinGW `as.exe` مع المسارات التي يزيد طولها على 260 حرفًا. إذا أبلغ البناء عن `PATH` ، فاضبط `CreateProcess`.
- قصيرًا، مثل `dlltool` . وعندها ستوجد الملفات التنفيذية هناك بدلًا من
  تنطبق هذه الخطوات على مجموعة أدوات Windows GNU فقط. لم تُشغّل عمليات البناء على Linux أو macOS أو MSVC لهذا المثال. `Can't open def file`الفروق في الترحيل `CARGO_TARGET_DIR`هذه هي التغييرات من خادم وعميل rmcp 2.x من حقبة 2025-11-25 إلى هذا المثال المؤرخ
  `C:\t`2026-07-28. كان rmcp 3.0.0 أول إصدار يدعم 2026-07-28. `target\debug`.

بدء العميل
في rmcp 2.x،

## ينفّذ

، ثم
. يستدعي هذا العميل

- **مع.** ويرسل `client_config.serve(transport)` ويختار أول إصدار مفضّل يدرجه الخادم.
  `initialize`المصافحة `notifications/initialized`تُتفاوض جلسة 2025-11-25 مرة واحدة. أما 2026-07-28 فلا تتضمن
  `serve_with_lifecycle` مصافحة. لا يسرد هذا الخادم سوى 2026-07-28، لذا ترفض rmcp
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  قديمة باستخدام `server/discover` البيانات الوصفية للطلب
  في 2025-11-25، تحمل الجلسة الإصدار و
- **القدرات. أما الآن، فيحمل كل طلب.** مع إصدار البروتوكول،
  ومعلومات العميل وقدراته. ويرفض الخادم
  `initialize` إصدارًا غير مدعوم `-32022`.
- **أو حقولًا مفقودة.** HTTP
  تستخدم خوادم 2025-11-25 `_meta` ومجرى GET و
  . لا يرسل هذا الخادم ترويسة جلسة. ويستخدم
  التي أُعيدت تسميتها من (`-32022`) و (`-32602`).
- **حالة الخادم.** كانت حالة المعالج تدوم طوال الجلسة. أما عبر HTTP، فإن rmcp `Mcp-Session-Id`تنشئ الآن معالجًا جديدًا لكل طلب، لذا يوجد مخزن السلال خارج
  `with_stateful_mode`المعالج.
  `with_legacy_session_mode(false)` (نتائج الأدوات `with_stateful_mode`) كانت تُرجع
  `with_stateless_protocol_metadata_required(true)`.
- **. أما الآن فتُرجع.** النتيجة المتوافقة مع MRTR
  تحوّل
  سياسة الإصدارات
- **كان الإصدار يُحدَّد ضمنيًا. أما الآن، فإن.** `call_tool` و `CallToolResult`يحددان 2026-07-28. ويستخدم العميل
  ، لا `CallToolResponse`; `.into()` ، لذا فإن النظير القديم
  `CallToolResult`.
- **يُعدّ خطأً، لا خفضًا صامتًا للإصدار..** لمعرفة كيفية اختيار
  `supported_protocol_versions()` و `get_info().with_protocol_version(...)`
  بروتوكول، راجع بطاقة ترحيل `Discover`Rust `Auto`. ولمقارنة الأوضاع بنفسك، شغّل
  المثال مع نظير:

توقّع `Discover` . الأوضاع هي `Auto` ، و
[. وبالنسبة إلى نظير HTTP، مرّر](../../../20-migrate-legacy-peer/cards/rust.md)بدلًا من أمر.
المصادر: `lifecycle` ملاحظات إصدار rmcp-v3.0.0

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

و `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`دليل ترحيل RMCP 3.0
إصدار rmcp-v3.12.1 `initialize`, `discover`, `auto`وسجل `auto-pinned`التغييرات
سجل تغييرات المواصفة `http <url>` دورة الحياة

و

- [نقل Streamable HTTP‌](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ملاحظات إصدار rmcp-v3.0.0 [و](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [دليل ترحيل RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  إصدار rmcp-v3.12.1 [و](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- سجل التغييرات [المواصفة](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [سجل التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  دورة الحياة [ونقل Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->