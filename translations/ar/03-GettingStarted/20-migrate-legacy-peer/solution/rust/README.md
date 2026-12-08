# تمرين النظير القديم في Rust

> يستهدف هذا الدرس [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يشغّل مشروع Cargo هذا تمرين النظير القديم/النظير الحديث في الدرس باستخدام
حزمة تطوير البرامج الرسمية لـ Rust، `rmcp` 3.12.1. تبدأ الاختبارات تشغيل نظراء Python المجمدين في
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)، وتتصل بكل نمط من أنماط دورة حياة rmcp، وتسجّل
كل رسالة JSON-RPC. وتثبت المراجعة التي جرى تشغيلها، وتفشل عند الرجوع الصامت
إلى إصدار أقدم، وتبلّغ عن ميزة غير مدعومة على نحو مختلف عن الإبلاغ عن ميزة فاشلة.
اقرأ [الدرس](../../README.md) و
[بطاقة ترحيل Rust](../../cards/rust.md) أولاً.

## المتطلبات الأساسية

- Rust 1.100.1 (إصدار اللغة 2024، `rust-version = "1.100"`). تثبّت الحزمة
  `rmcp = "=3.12.1"`، كما أن `Cargo.lock` مضمن في المستودع، لذا مرّر دائمًا
  `--locked`.
- Python 3.13 على `PATH` بوصفه `python`. لا تستخدم النظائر سوى المكتبة القياسية،
  لذا لا حاجة إلى تثبيت أي شيء. لاستخدام مفسّر آخر، عيّن متغير البيئة `PYTHON`
  إلى مساره.

تستخدم اختبارات HTTP نقل reqwest الخاص بـ rmcp دون TLS، لذا لا يحتاج البناء إلى
مترجم C. في سلسلة أدوات Windows GNU، اتبع
[ملاحظات سلسلة أدوات Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
الواردة في الدرس 17.

## تشغيل الاختبارات

من هذا المجلد:

```powershell
cargo test --locked
```

توقّع أربعة أسطر للنتائج، سطرًا واحدًا لكل ملف ثنائي للاختبار:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

يستغرق `tests\selection.rs` نحو 13 ثانية، لأن `Auto` ينتظر 10 ثوانٍ
نظيرًا صامتًا قبل أن يعود إلى البديل. ويجري كل بدء تشغيل ضمن حد زمني،
لذا يؤدي تعطل أحد النظائر إلى فشل الاختبار بدلاً من تعليقه.

## محتويات المشروع

- يحتوي [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) على المساعدات. وهي تحاكي
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - يغلّف `Recording` أي نقل لعميل rmcp ويكتب كل رسالة إلى
    `Trace`، بالتنسيق نفسه الذي يتخذه `{"dir", "message"}` في آثار Python.
  - يستدعي `connect` الدالة `serve_with_lifecycle` داخل `tokio::time::timeout`.
  - يفشل `refuse_downgrade` ما لم يختر rmcp الإصدار 2026-07-28.
  - يحدّد `prove_revision` و`require_modern`، استنادًا إلى الأثر وحده، المراجعة
    التي جرى تشغيلها.
  - تُعيد `try_tool` و`try_resources` إحدى القيم `ok` أو `unsupported` أو `failed`.
  - يتحقق `check_output` من `structuredContent` مقابل
    `outputSchema` الخاص بالأداة. وهو يغطي `type` و`properties` و`required` و`items`،
    وهو ما يكفي لأداة هذا الدرس. استخدم أداة تحقق كاملة من JSON Schema
    في بيئة الإنتاج.
- يشرح [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) كيفية اختيار كل من `Discover` و`Auto`
  للمراجعة.
- يشرح [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) ردود Streamable HTTP.
- يشرح [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) نتائج عدم الدعم والإخفاق
  ومخطط الإخراج.

النظائر هي:

| النظير | السلوك |
| --- | --- |
| `auth_error_peer.py` مع `WEATHER_TOKEN=let-me-in` | خادم صارم بالإصدار 2026-07-28. يرفض `initialize` مع `-32022`. ومن دون الرمز، يُعيد `get_forecast` القيمة `-32010`. |
| `legacy_peer.py --discover-error <reply>` | خادم مجمّد بالإصدار 2025-11-25، لا يدعم سوى إمكانية `tools`. تحدد `<reply>` كيفية إجابته عن `server/discover`. |
| `broken_peer.py --mode silent` | يقرأ الطلبات ولا يجيب عنها أبدًا. |
| `http_peer.py --discover-status <status>` | خادم Streamable HTTP مجمّد بالإصدار 2025-11-25، يجيب عن `server/discover` بالقيمة `<status>`. |

## ما الذي يثبته كل اختبار

| الاختبار | ما الذي يثبته | قاعدة المواصفة |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | يختار `Discover` الإصدار 2026-07-28. وتكون الرسائل على السلك `server/discover` و`tools/list` و`tools/call`، من دون `initialize`. ويُعيد `get_forecast` القيمة `structuredContent` المطابقة لـ `outputSchema`، كما يقبل `require_modern` الأثر. | ينبغي لعميل يعمل في حقبتين «**أن** يستطلع باستخدام `server/discover` قبل إرسال أي طلب آخر» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | مع `-32601` و`-32602` و`-32000`، يُعيد `Discover` خطأ النظير بعد إرسال `server/discover` فقط. ويرسل `Auto` القيمة `initialize` عند الإصدار 2025-11-25 ويختار 2025-11-25، ويلتقطه `refuse_downgrade`. وتوقف نتيجة `{}` كلا النمطين مع `ExpectedInitResult`. ومع النظير الحديث، يختار `Auto` أيضًا الإصدار 2026-07-28. | «**يجب ألا** يُربط الرجوع إلى إصدار أقدم برمز خطأ محدد واحد» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). ويفشل العميل المقتصر على الإصدارات الحديثة عند اتصاله بخادم قديم: «على stdio، **ينبغي** للعملاء إرسال `server/discover` أولاً للإخفاق على نحو حتمي؛ ثم يعرض العميل للمستخدم خطأً يوضح كيفية المعالجة» ([إصدارات البروتوكول](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | من دون `legacy_version`، يطلب الرجوع إلى الإصدار الأقدم `initialize` الإصدار 2026-07-28، وهو الإصدار `ClientConfig`. ومع ذلك، يجيب النظير القديم بالإصدار 2025-11-25. | سلوك حزمة تطوير البرامج. راجع [البطاقة](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | يرفض حارس الأثر أثرًا بالإصدار 2025-11-25 حتى مع نجاح استدعاء الأداة. ويترك فشل `Discover` أثرًا غير مثبت، فيرفضه الحارس أيضًا. | قاعدة الإصدارات نفسها: اعرض خطأً يوضح كيفية المعالجة، ولا تتابع التشغيل بصمت. |
| `silent_peers_are_bounded` | يعود `Auto` إلى الإصدار الأقدم بعد 10 ثوانٍ من الصمت. ولا يُعيد `Discover` أي نتيجة من تلقاء نفسه، لذا يوقفه الحد الزمني الذي يحدده المستدعي (3 ثوانٍ هنا). وبعد رجوع `Auto` إلى الإصدار الأقدم، ينتظر `initialize` دون حد زمني خاص به، لذا لا يوقف النظير المتعطل إلا الحد الزمني الذي يحدده المستدعي (13 ثانية هنا). | يُعد النظير الذي «لا يستجيب خلال مهلة معقولة» نظيرًا قديمًا ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | يوقف ردّ 401 أو 403 على `server/discover` كلا النمطين، مع تحدي `WWW-Authenticate` الصادر عن `auth_challenge()`. ولا يرسل أي منهما `initialize`. | يصدر 401 و403 عن [التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)، لا عن إصدارات البروتوكول، لذا فهما ليسا دليلاً على الحقبة (سياسة الدرس). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | يحوّل rmcp استجابة 400 فارغة إلى `-32600`. يعيدها `Discover`؛ ويعود `Auto` إلى 2025-11-25. | يمكن لعميل يعمل بالعصرين "**أن يكتشف**" العصر الذي يطبّقه الخادم بمحاولة إرسال طلب حديث أولًا. عند `400 Bad Request`، "**ينبغي**" للعميل فحص متن الاستجابة قبل الرجوع إلى إصدار أقدم" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | لا يملك النظير القديم إمكانية `resources` ولا أداة `get_alerts`. وكلاهما `unsupported`، ولا تحتوي بنية الاتصال على `resources/list`، ولا تتضمن سوى `tools/call` واحدة، وذلك من أجل `get_forecast`. | "**يجب**" على كلا الطرفين «استخدام الإمكانات التي تم التفاوض عليها بنجاح فقط» ([دورة حياة 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | من دون الرمز المميّز، يعيد `get_forecast` القيمة `-32010`. وتكون النتيجة `failed`، ويبقى العميل على 2026-07-28، ولا يرسل أي شيء `initialize`، في كلا الوضعين. | المسبار وحده هو ما يحدد العصر. ففشل الاستدعاء يعني الإخفاق في الاستقصاء (سياسة الدرس). |
| `a_guarded_discover_fails_both_modes` | عندما يرفض النظير `server/discover` مع `-32010`، يعيد `Discover` القيمة `-32010`. ويتعامل `Auto` معه على أنه قديم، ويرسل `initialize`، ويعيد `LegacyFallbackFailed` مع `-32010` و`-32022` الخاص بالنظير الصارم. | أي شيء سوى خطأ حديث معروف «يعرّف خادمًا قديمًا» ([إصدارات البروتوكول](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). لا تسمح سياسة الدرس بالرجوع إلى إصدار أقدم عند حدوث خطأ في الصلاحيات؛ وفي Rust، استخدم `Discover` لذلك. |
| `output_that_breaks_the_schema_is_a_failure` | مع `--bad-output`، يعيد `call_tool` في rmcp قيمة `structuredContent` السيئة باعتبارها نجاحًا. ويُبلغ `try_tool` عن `failed`، في كلا العصرين. | «**يجب** على الخوادم تقديم نتائج منظّمة تتوافق مع هذا المخطط. و**ينبغي** للعملاء التحقق من توافق النتائج المنظّمة مع هذا المخطط» ([الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

يختبر اختبارا الوحدة في `src/lib.rs` كلًا من `check_output` وأن
`prove_revision` يضع علامة على طلب لا يتضمن إصدار `_meta` الخاص بـ 2026-07-28.

## ما يفعله rmcp وما لا يفعله

رصدنا هذه السلوكيات في rmcp 3.12.1. توجد أسطر المصدر في
[بطاقة ترحيل Rust](../../cards/rust.md).

- لا يعود `Discover` إلى إصدار أقدم مطلقًا. بل يعيد خطأ النظير، وليس لديه
  مهلة خاصة به.
- يعود `Auto` إلى إصدار أقدم عند أي خطأ JSON-RPC صادر عن المسبار، باستثناء الأخطاء الحديثة
  `-32022` و`-32021` و`-32020`. وتوضح الاختبارات ذلك مع `-32601`،
  و`-32602` و`-32000` و`-32600` (HTTP) و`-32010`. كما يعود إلى إصدار أقدم بعد
  10 ثوانٍ من الصمت. وهذه المهلة غير قابلة للتهيئة.
- بعد عودة `Auto` إلى إصدار أقدم، لا تكون لطلب `initialize` مهلة. أَحِط
  بدء التشغيل بـ `tokio::time::timeout` في كلا الوضعين.
- النجاح الذي لا يكون `DiscoverResult`، مثل `{}`، يوقف كلا الوضعين
  مع `ExpectedInitResult`. ويصنّف جدول stdio في الدرس هذه الاستجابة على أنها قديمة،
  لذا لا يعود `Auto` إلى إصدار أقدم في الحالات التي يقول الدرس إنه يجوز فيها ذلك.
- عبر HTTP، يظل الخطآن 401 و403 خطأَي نقل، لذا لا يخفض `Auto`
  الإصدار. ويعيد `auth_challenge()` قيمة `WWW-Authenticate` لكليهما،
  لكن `is_authorization_required()` لا يكون `true` إلا مع 401.
- لا يتحقق rmcp من `structuredContent` مقابل `outputSchema` على
  العميل. تحقّق منه بنفسك، كما يفعل `try_tool`.

## لم يتم التحقق منه

- **المنصات الأخرى.** أجرينا الاختبارات على Windows فقط باستخدام
  سلسلة أدوات `x86_64-pc-windows-gnu`. ولم تُجرَ عمليات بناء Linux وmacOS وMSVC.

- **التنسيق والفحوصات الساكنة.** لم تكن `rustfmt` و`clippy` مثبّتتين في
  سلسلة أدوات التحقق، لذا لم يتم تشغيل `cargo fmt --check` و`cargo clippy`.

- **ما لم تشملْه الاختبارات.** لا تختبر الاختبارات إعادة المحاولة `-32022`،
  أو `-32020` أو `-32021` في المسبار، أو جولات MRTR `input_required`، أو
  امتداد Tasks. ولا ينتج أي نظير ثابت في هذا الدرس هذه الاستجابات.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->