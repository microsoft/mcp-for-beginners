# خادم Rust الأول

يستهدف هذا الدرس [مواصفة MCP‏ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يستخدم هذا المثال حزمة SDK الرسمية لـ Rust `rmcp` 3.12.1.

شغّل خادم Rust محليًا يوفّر أداة للجمع.

## ما ستتعلّمه

ابدأ الخادم عبر stdio وافحص أداته.

## المتطلبات الأساسية

استخدم Rust 1.100.1 (وإصدار 2024)؛ راجع [rustup](https://rustup.rs/). Inspector
تتطلب أيضًا أوامر [Node.js](https://nodejs.org/).
نفّذ الأوامر أدناه من هذا الدليل.
راجع [درس الخادم الأول](../../README.md).

## -1- تثبيت التبعيات وبناء المشروع

```bash
cargo build --locked
```

## -2- تشغيل العينة

```bash
cargo run --locked
```

يستخدم الخادم نقل stdio وينتظر عميلًا على stdin. قد يقوم Cargo بطباعة
معلومات البناء. اضغط `Ctrl+C` لإيقافه.

## -3- اختبار العينة

شغّل اختبارات الحساب وعميل SDK الرسمي والبروتوكول الخام:

```bash
cargo test --locked
```

يستخدم العميل `server/discover`، ثم يرسل الإصدار والإمكانات في كل
طلب `_meta`. لا يلزم إجراء مصافحة تهيئة. وتتحقق الاختبارات أيضًا من
`resultType`وتلميحات التخزين المؤقت للقائمة ورفض إصدار بروتوكول غير مدعوم.

### تجهيز MCP Inspector 2.18.0

تستخدم الأوامر أدناه واجهة CLI المبنية من
[مصدر Inspector الرسمي 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
إذا لم تكن حزمة npm المطابقة متاحة في مستودعك، فابنِها من المصدر.
في دليل أدوات منفصل، نفّذ:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

في PowerShell، استخدم [دليل البناء من المصدر](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ثم عيّن `$env:INSPECTOR_CLI = $inspector`. استخدم `$env:INSPECTOR_CLI` بدلًا من
لـ `"$INSPECTOR_CLI"` أدناه، واستبدل كل `\` لاحقة بعلامة الاقتباس الخلفي.
عُد إلى دليل عينة Rust قبل تشغيل أوامر Inspector.
يرشّح Inspector بيئة الخادم. بالنسبة إلى تثبيت Rust خاص بالجلسة، مرّر
متغيرات البيئة `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`، و
`CARGO_TARGET_DIR` صراحةً باستخدام خيارات متكررة `-e KEY=VALUE` قبل `--`.

يشغّل Inspector نسخته الخاصة من الخادم، لذا لا تحتاج إلى إبقاء الخادم
الذي شغّلته في الخطوة 2 قيد التشغيل.

لسرد الأدوات، نفّذ:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

ينبغي أن ترى أداة `add` مع معاملات `a` و `b` عددية.

لاستدعاء الأداة، نفّذ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ينبغي أن يتضمن محتوى الأداة المُعاد `3` وأن يشير إلى عدم وجود خطأ في الأداة.

يعرض Inspector محتوى الأداة، لا غلاف الرسالة الكامل على السلك. أما اختبارات البروتوكول الخام
فتتحقق بشكل منفصل من `resultType: "complete"`. أما
`--protocol-era modern` فيحدّد البروتوكول القائم على الاكتشاف.

## ما تعلّمته

وفّر أداة آلة حاسبة ذات أنواع محددة عبر stdio واكتشفها باستخدام
طلب MCP مستقل بذاته.

## استكشاف الأخطاء وإصلاحها

إذا تعذّر على Inspector بدء الخادم، فتحقّق من تثبيت Rust وCargo
ومن أن الأمر `cargo build --locked` ينجح في هذا الدليل.

## اختبر فهمك

هل يحتاج Inspector إلى إبقاء خادم الخطوة 2 قيد التشغيل؟ لا. فأوامر Inspector الموضّحة
تشغّل خادمها الخاص.

## الملخّص

يشغّل Inspector الخادم ويستدعي أداة الجمع فيه عبر stdio.

## ما الخطوة التالية

تابع مع [عميلك الأول](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->