# Rust کا Streamable HTTP سرور

یہ سبق درج ذیل ورژن کو ہدف بناتا ہے: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Streamable HTTP کے ذریعے مقامی Rust کیلکولیٹر سرور چلائیں۔

## آپ کیا سیکھیں گے

HTTP کے ذریعے جمع کرنے کا ٹول فراہم کریں اور اس کی جانچ کریں۔

## پیشگی تقاضے

سرکاری Rust SDK ورژن `rmcp` اور Inspector کے لیے Node.js استعمال کریں۔
Rust 1.100.1 استعمال کریں (edition 2024).
نیچے دی گئی کمانڈز اس ڈائریکٹری سے چلائیں۔
جائزہ لیں [Streamable HTTP کے سبق کا](../../../README.md).

## -1- انحصاریاں انسٹال کریں اور پروجیکٹ بنائیں

```bash
cargo build --locked
```

## -2- نمونہ چلائیں

```bash
cargo run --locked
```

سرور یہاں سنتا ہے `http://127.0.0.1:8000` اور Streamable HTTP کے ذریعے MCP فراہم کرتا ہے
اس پتے پر `/mcp`. ماخذ سے بنائے گئے Inspector 2.18.0 CLI کو اس طرح تیار کریں جیسا کہ
[سرور کی پہلی ہدایات میں بتایا گیا ہے](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
پھر جدید پروٹوکول موڈ میں اس کی جانچ کریں:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

ٹول کال متن واپس کرتی ہے `6` کے ساتھ `isError: false`. PowerShell میں،
`$env:INSPECTOR_CLI` کی جگہ `"$INSPECTOR_CLI"` اور ہر آخری
`\` کی جگہ بیک ٹِک استعمال کریں۔

یہ سیکھنے کے لیے مقامی، غیر تصدیق شدہ نمونہ ہے، پروڈکشن میں تعیناتی نہیں۔
یہ صرف loopback پر bind ہوتا ہے اور `Host` ہیڈر کو چیک کرتا ہے۔ براؤزر کی وہ درخواستیں جن میں
`Origin` ہیڈر ہو، مسترد کر دی جاتی ہیں؛ کمانڈ لائن کلائنٹس جن میں `Origin` نہ ہو، انہیں اجازت ہے۔

ہر درخواست اپنا پروٹوکول سیاق و سباق `_meta` اور معیاری
`Mcp-Method` ہیڈر (`Mcp-Name` ٹول کالز کے لیے)استعمال کرتی ہے۔ سرور stateless
جوابات استعمال کرتا ہے، نہ کہ initialization handshake، session IDs یا GET event stream۔

## -3- نمونے کی جانچ کریں

```bash
cargo test --locked
```

ٹیسٹ ایک غیر استعمال شدہ loopback پورٹ پر bind ہوتے ہیں اور discovery، فہرست سازی اور جمع کرنے کے عمل کو
سرکاری Rust کلائنٹ اور خام HTTP درخواستوں کے ذریعے آزماتے ہیں۔ وہ نتائج کی اقسام،
فہرست کے cache hints، غیر معاون ورژنز، مسترد شدہ براؤزر origins اور hosts،
اور session ID اور GET endpoint کی عدم موجودگی کو جانچتے ہیں۔

## آپ نے کیا سیکھا

فی درخواست سیاق و سباق کے ساتھ، stateless Streamable HTTP کے ذریعے کیلکولیٹر ٹول فراہم کریں۔

## مسائل کا حل

اگر Inspector کنیکٹ نہیں ہو پا رہا، تو دیکھیں کہ سرور پورٹ 8000 پر چل رہا ہے اور
کہ کوئی دوسرا عمل یہ پورٹ استعمال نہیں کر رہا۔

## اپنی سمجھ جانچیں

کیا loopback سرور پروڈکشن میں تعیناتی ہے؟ نہیں۔ یہ کال کرنے والوں کی تصدیق نہیں کرتا
اور مقامی طور پر سیکھنے کے لیے بنایا گیا ہے۔

## خلاصہ

سرور HTTP کے ذریعے مقامی، غیر تصدیق شدہ جمع کرنے کا ٹول فراہم کرتا ہے۔

## آگے کیا ہے

جاری رکھیں [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->