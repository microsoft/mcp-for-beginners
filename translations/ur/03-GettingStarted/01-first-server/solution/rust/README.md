# Rust کا پہلا سرور

یہ سبق [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ نمونہ آفیشل Rust SDK `rmcp` 3.12.1.

ایک مقامی Rust سرور چلائیں جو جمع کرنے کا ایک ٹول فراہم کرتا ہے۔

## آپ کیا سیکھیں گے

سرور کو stdio کے ذریعے چلائیں اور اس کے ٹول کا معائنہ کریں۔

## ضروریات

Rust 1.100.1 استعمال کریں (ایڈیشن 2024)؛ دیکھیے [rustup](https://rustup.rs/)۔ Inspector
کمانڈز کے لیے یہ بھی ضروری ہے: [Node.js](https://nodejs.org/).
نیچے دی گئی کمانڈز اس ڈائریکٹری سے چلائیں۔
جائزہ لیں [پہلے سرور کا سبق](../../README.md).

## -1- انحصار انسٹال کریں اور پروجیکٹ بنائیں

```bash
cargo build --locked
```

## -2- نمونہ چلائیں

```bash
cargo run --locked
```

سرور stdio ٹرانسپورٹ استعمال کرتا ہے اور stdin پر کلائنٹ کا انتظار کرتا ہے۔ Cargo ممکن ہے
تعمیر کی معلومات دکھائے۔ اسے روکنے کے لیے دبائیں `Ctrl+C` ۔

## -3- نمونے کی جانچ کریں

حساب، آفیشل SDK کلائنٹ، اور خام پروٹوکول کی جانچیں چلائیں:

```bash
cargo test --locked
```

کلائنٹ استعمال کرتا ہے `server/discover`، پھر ہر ایک میں ورژن اور صلاحیتیں بھیجتا ہے
درخواست `_meta`۔ ابتدا کرنے کے لیے ہینڈشیک کی ضرورت نہیں ہے۔ جانچیں یہ بھی دیکھتی ہیں کہ
`resultType`، فہرست کے کیش اشارے، اور غیر معاون پروٹوکول ورژن کو مسترد کرنے کی تصدیق کرتی ہیں۔

### MCP Inspector 2.18.0 تیار کریں

نیچے دی گئی کمانڈز اس سے بنے CLI کو استعمال کرتی ہیں
[آفیشل Inspector 2.18.0 سورس](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
اگر آپ کی رجسٹری میں مماثل npm پیکیج دستیاب نہ ہو تو سورس سے بنائیں۔
ایک الگ tools ڈائریکٹری میں یہ چلائیں:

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

PowerShell میں استعمال کریں [سورس سے بنانے کی رہنمائی](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
پھر سیٹ کریں `$env:INSPECTOR_CLI = $inspector`۔ استعمال کریں `$env:INSPECTOR_CLI` کی جگہ
کا `"$INSPECTOR_CLI"` نیچے، اور ہر آخری `\` کو backtick سے بدل دیں۔
Inspector کمانڈز چلانے سے پہلے Rust کے نمونے والی ڈائریکٹری میں واپس جائیں۔
Inspector سرور کے ماحول کو فلٹر کرتا ہے۔ سیشن تک محدود Rust
انسٹالیشن کے لیے، آگے بھیجیں `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`، اور
`CARGO_TARGET_DIR` بار بار استعمال ہونے والے `-e KEY=VALUE` اختیارات کے ذریعے واضح طور پر، اس سے پہلے کہ `--`.

Inspector سرور کی اپنی نقل شروع کرتا ہے، اس لیے آپ کو مرحلہ 2 والا سرور
چلتا ہوا رکھنے کی ضرورت نہیں ہے۔

ٹولز کی فہرست دیکھنے کے لیے چلائیں:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

آپ کو یہ نظر آنا چاہیے `add` ٹول، اس کے `a` اور `b` عددی پیرامیٹرز کے ساتھ۔

ٹول چلانے کے لیے یہ کمانڈ دیں:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

واپس کیے گئے ٹول کے مواد میں یہ شامل ہونا چاہیے `3` اور یہ ظاہر کرنا چاہیے کہ ٹول میں کوئی خرابی نہیں ہوئی۔

Inspector مکمل wire envelope کے بجائے ٹول کا مواد دکھاتا ہے۔ خام
پروٹوکول کی جانچیں الگ سے تصدیق کرتی ہیں `resultType: "complete"`۔
`--protocol-era modern` اختیار دریافت پر مبنی پروٹوکول منتخب کرتا ہے۔

## آپ نے کیا سیکھا

stdio پر ٹائپ شدہ کیلکولیٹر ٹول فراہم کریں اور اسے دریافت کریں، ایک
خود کفیل MCP درخواست کے ذریعے۔

## مسائل کا حل

اگر Inspector سرور شروع نہ کر سکے تو تصدیق کریں کہ Rust اور Cargo انسٹال ہیں
اور یہ کہ `cargo build --locked` اس ڈائریکٹری میں کامیابی سے چلتا ہے۔

## اپنی سمجھ کو جانچیں

کیا Inspector کو مرحلہ 2 والا سرور چلتا رکھنے کی ضرورت ہے؟ نہیں۔ دکھائی گئی
Inspector کمانڈز اپنا سرور خود شروع کرتی ہیں۔

## خلاصہ

Inspector سرور شروع کرتا ہے اور stdio کے ذریعے اس کے جمع کرنے والے ٹول کو چلاتا ہے۔

## اگلا مرحلہ

جاری رکھیں [اپنے پہلے کلائنٹ کے ساتھ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->