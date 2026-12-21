# تمرين النظير القديم في Rust

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يشغّل مشروع Cargo هذا تمرين الدرس الخاص بالنظير القديم/والنظير الحديث باستخدام
حزمة SDK الرسمية لـ Rust، `rmcp` 3.12.1. وتبدأ الاختبارات نظراء Python المجمّدين في
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)، وتتصل بكل وضع من أوضاع دورة حياة rmcp، وتسجل
كل رسالة JSON-RPC. وتثبت أي مراجعة شُغّلت، وتفشل عند حدوث
تراجع صامت، وتبلّغ عن الميزة غير المدعومة على نحو مختلف عن الميزة التي فشل تشغيلها.
اقرأ [الدرس](../../README.md) و
[بطاقة الترحيل إلى Rust](../../cards/rust.md) أولاً.

## المتطلبات الأساسية

- Rust 1.100.1 (الإصدار 2024، `rust-version = "1.100"`). وتثبّت الحزمة الإصدار
  `rmcp = "=3.12.1"`، كما أن `Cargo.lock` مدرج في المستودع، لذا مرّر دائماً
  `--locked`.
- Python 3.13 على `PATH` باعتباره `python`. ولا تستخدم النظائر سوى المكتبة القياسية،
  لذا لا تحتاج إلى تثبيت أي شيء. لاستخدام مفسّر آخر، عيّن متغير البيئة `PYTHON`
  على مساره.

تستخدم اختبارات HTTP ناقل reqwest الخاص بـ rmcp من دون TLS، لذا لا يحتاج البناء إلى
مُصرّف C. عند استخدام سلسلة أدوات Windows GNU، اتبع
[ملاحظات سلسلة أدوات Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
الواردة في الدرس 17.

## تشغيل الاختبارات

من هذا المجلد:

```powershell
cargo test --locked
```

توقّع ظهور أربعة أسطر للنتائج، سطر واحد لكل ملف ثنائي للاختبار:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` يستغرق نحو 13 ثانية، لأن `Auto` ينتظر 10 ثوانٍ
للنظير الصامت قبل الرجوع إلى البديل. ويجري كل بدء تشغيل ضمن حد زمني،
لذا يؤدي تعطل النظير إلى فشل الاختبار بدلاً من تعليقه.

## محتويات المشروع

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) يحتوي على المساعدات. وهي تحاكي
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` يلتف حول أي ناقل لعميل rmcp ويكتب كل رسالة في
    `Trace`، بالشكل نفسه `{"dir", "message"}` الذي تتبعه آثار Python.
  - `connect` يستدعي `serve_with_lifecycle` داخل `tokio::time::timeout`.
  - `refuse_downgrade` يفشل ما لم يختر rmcp الإصدار 2026-07-28.
  - `prove_revision` و `require_modern` يحددان من الأثر وحده أي
    مراجعة شُغّلت.
  - `try_tool` و `try_resources` يعيدان `ok`, `unsupported`، أو `failed`.
  - `check_output` يفحص `structuredContent` مقابل
    `outputSchema`الخاصة بالأداة. ويغطي `type`, `properties`, `required`، و `items`,
    وهذا كافٍ لأداة هذا الدرس. استخدم مدقّقاً كاملاً لمخطط JSON
    في بيئة الإنتاج.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) يغطي كيفية `Discover` واختيار مراجعة. `Auto`
  يغطي ردود Streamable HTTP.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) يغطي النتائج غير المدعومة والفاشلة
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) ومخطط الإخراج.
  النظائر هي:

النظير

| السلوك | خادم صارم للإصدار 2026-07-28. يرفض |
| --- | --- |
| `auth_error_peer.py` مع `WEATHER_TOKEN=let-me-in` | . ومن دون الرمز، `initialize` مع `-32022`يعيد `get_forecast` إمكانية `-32010`. |
| `legacy_peer.py --discover-error <reply>` | خادم مجمّد للإصدار 2025-11-25، لا يملك سوى `tools` الإمكانية. `<reply>` يحدّد كيفية إجابته عن `server/discover`. |
| `broken_peer.py --mode silent` | يقرأ الطلبات ولا يجيب أبداً. |
| `http_peer.py --discover-status <status>` | خادم Streamable HTTP مجمّد للإصدار 2025-11-25، يجيب `server/discover` مع `<status>`. |

## ما يثبته كل اختبار

| الاختبار | ما يثبته | قاعدة المواصفة |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` يختار الإصدار 2026-07-28. ويكون الاتصال `server/discover`, `tools/list`, `tools/call`، من دون `initialize`. `get_forecast` يعيد `structuredContent` ما يطابق `outputSchema`، و `require_modern` يقبل الأثر. | عميل يدعم كلا العصرين "**ينبغي** أن يستقصي باستخدام `server/discover` قبل إرسال أي طلب آخر" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | في مواجهة `-32601`, `-32602`، و `-32000`, `Discover` يعيد خطأ النظير بعد إرسال `server/discover`. `Auto` يرسل `initialize` عند الإصدار 2025-11-25 ويختار 2025-11-25، كما `refuse_downgrade` يلتقطه. وتتوقف نتيجة `{}` كلا الوضعين مع `ExpectedInitResult`. وفي مواجهة النظير الحديث، `Auto` يختار أيضاً الإصدار 2026-07-28. | "يجب ألا يكون الرجوع إلى البديل **مرتبطاً** برمز خطأ واحد محدد" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). ويفشل عميل حديث فقط عند اتصاله بخادم قديم: "على stdio، ينبغي للعملاء **أن** يرسلوا `server/discover` أولاً كي يفشلوا بشكل حتمي؛ ثم يعرض العميل للمستخدم خطأً يوضح الإجراء المناسب" ([تعيين الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | من دون `legacy_version`، يطلب الرجوع إلى البديل `initialize` الإصدار 2026-07-28، وهو `ClientConfig` إصدار. ويظل النظير القديم يجيب بالإصدار 2025-11-25. | سلوك SDK. راجع [البطاقة](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | يرفض حارس الأثر أثراً للإصدار 2025-11-25 حتى إن نجح استدعاء الأداة. أما الاستدعاء الفاشل `Discover` فيترك أثراً غير مثبت، وهو ما يرفضه الحارس أيضاً. | قاعدة تعيين الإصدار نفسها: اعرض خطأً يوضح الإجراء المناسب، ولا تواصل العمل بصمت. |
| `silent_peers_are_bounded` | `Auto` يرجع إلى البديل بعد 10 ثوانٍ من الصمت. `Discover` لا يعود من تلقاء نفسه، لذا يوقفه حدّ المستدعي (وهو 3 ثوانٍ هنا) عند انقضائه. وبعد أن `Auto` يرجع إلى البديل، ينتظر على `initialize` من دون حد زمني خاص به، لذا لا يوقف النظير المتعطل إلا حدّ المستدعي (وهو 13 ثانية هنا). | النظير الذي «لا يستجيب خلال مهلة معقولة» يُعد قديماً ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | إن حدوث 401 أو 403 على `server/discover` يوقف كلا الوضعين، مع `WWW-Authenticate` التحدي من `auth_challenge()`. ولا يرسل أي منهما `initialize`. | يصدر 401 و403 عن [التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)، وليس عن تعيين الإصدار، لذا لا يشكلان دليلاً على الحقبة (سياسة الدرس). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | يحوّل rmcp استجابة 400 فارغة إلى `-32600`. `Discover` يعيدها؛ أما `Auto` فيرجع إلى الإصدار 2025-11-25. | عميل يدعم كلا العصرين "**يجوز له** اكتشاف الحقبة التي ينفذها الخادم عن طريق تجربة طلب حديث أولاً. وعلى `400 Bad Request`، ينبغي للعميل **أن** يفحص نص الاستجابة قبل الرجوع إلى البديل" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | لا يملك النظير القديم `resources` الإمكانية ولا `get_alerts` الأداة. وكلاهما `unsupported`، ولا يتضمن الاتصال `resources/list` ولديه واحد فقط `tools/call`، وذلك من أجل `get_forecast`. | كلا الطرفين **يجب عليهما** «استخدام الإمكانات التي جرى التفاوض عليها بنجاح فقط» ([دورة حياة 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | من دون الرمز، `get_forecast` يعيد `-32010`. والنتيجة هي `failed`، ويظل العميل على الإصدار 2026-07-28، ولا يُرسل أي شيء `initialize`في كلا الوضعين. | المسبار وحده هو ما يحدد الحقبة. أما فشل الاستدعاء فهو إخفاق في الاستقصاء (سياسة الدرس). |
| `a_guarded_discover_fails_both_modes` | عندما يرفض النظير `server/discover` مع `-32010`, `Discover` يعيد `-32010`. `Auto` يتعامل معه على أنه قديم، ويرسل `initialize`، ويعيد `LegacyFallbackFailed` مع `-32010` وخطأ النظير الصارم `-32022`. | أي شيء بخلاف خطأ حديث معروف «يحدد خادماً قديماً» ([تعيين الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). لا ترجع سياسة الدرس إلى البديل عند حدوث خطأ في الأذونات؛ وفي Rust، استخدم `Discover` لذلك. |
| `output_that_breaks_the_schema_is_a_failure` | مع `--bad-output`، يعيد `call_tool` rmcp قيمة `structuredContent` غير الصالحة على أنها نجاح. `try_tool` يبلّغ عن `failed`في الحقبتين. | «يجب على الخوادم **أن** تقدم نتائج منظّمة مطابقة لهذا المخطط. وينبغي للعملاء **أن** يتحققوا من مطابقة النتائج المنظّمة لهذا المخطط» ([الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

اختبارا الوحدة في `src/lib.rs` يتحققان من `check_output` وأن
`prove_revision` يرصد طلباً من دون إصدار 2026-07-28 `_meta` .

## ما يفعله rmcp وما لا يفعله

لاحظنا هذه السلوكيات في rmcp 3.12.1. وترد أسطر المصدر في
[بطاقة الترحيل إلى Rust](../../cards/rust.md).

- `Discover` لا يرجع أبداً إلى البديل. بل يعيد خطأ النظير، وليس لديه مهلة زمنية خاصة به.
  ينتهي مفعوله.
- `Auto` يرجع إلى البديل عند أي خطأ JSON-RPC في المسبار، باستثناء أخطاء
  الحديثة `-32022`, `-32021`، و `-32020`. وتُظهر الاختبارات ذلك عبر `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)، و `-32010`. كما يرجع إلى البديل بعد
  10 ثوانٍ من الصمت. ولا يمكن ضبط هذه المهلة.
- بعد أن `Auto` يرجع إلى البديل، لا تكون لطلب `initialize` مهلة زمنية. لذا أَحِط
  بدء التشغيل بـ `tokio::time::timeout` في كلا الوضعين.
- النجاح الذي لا يكون `DiscoverResult`، مثل `{}`، يوقف كلا الوضعين
  مع `ExpectedInitResult`. ويصنّف جدول stdio في الدرس هذه الاستجابة على أنها
  قديمة، لذا `Auto` لا يرجع إلى البديل في الحالات التي يقول الدرس إنه يجوز له فيها ذلك.
- عبر HTTP، يظل الخطأ 401 أو 403 خطأً في النقل، لذا `Auto` لا
  يخفض الإصدار. `auth_challenge()` يعيد قيمة `WWW-Authenticate` في كليهما، لكن
  هو `is_authorization_required()` مخصص `true` لـ 401 فقط.
- لا يتحقق rmcp من `structuredContent` مقابل `outputSchema` على
  العميل. تحقّق من ذلك بنفسك، كما `try_tool` يفعل.

## غير متحقق منه

- **منصات أخرى.** أجرينا الاختبارات على Windows فقط باستخدام سلسلة أدوات
  `x86_64-pc-windows-gnu` . ولم تُبنَ إصدارات Linux وmacOS وMSVC
  ولم
- **التنسيق وعمليات الفحص.** `rustfmt` و `clippy` لم يكونا مثبّتين في
  سلسلة أدوات التحقق، لذا `cargo fmt --check` و `cargo clippy` لم يتم
  تشغيلهما.
- **ما لم تشملْه الاختبارات.** لا تختبر الاختبارات `-32022` إعادة محاولة
  `-32020` أو `-32021` في المسبار، جولات MRTR `input_required` ، أو
  امتداد Tasks. ولا ينتج أي نظير مجمّد في هذا الدرس هذه الاستجابات.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->