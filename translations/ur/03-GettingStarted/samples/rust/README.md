# Rust کیلکولیٹر کا نمونہ

یہ سبق اس ہدف کے لیے ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ اختیاری نمونہ ساتھ پیش کرتا ہے [آپ کے پہلے سرور کو](../../01-first-server/README.md)
اور سرکاری Rust SDK 3.12.1 استعمال کرتا ہے `rmcp` 3.12.1.

Rust 1.100.1 استعمال کریں (ایڈیشن 2024).

## آپ کیا سیکھیں گے

مقامی کیلکولیٹر چلائیں اور دیکھیں کہ یہ غلط تقسیم کی اطلاع کیسے دیتا ہے۔

## ضروری شرائط

اوپر دیا گیا پہلے سرور کا سبق دیکھیں اور Rust 1.100.1 استعمال کریں۔ Inspector کے لیے
Node.js بھی درکار ہے۔

یہاں کیلکولیٹر کا حصہ ہے [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## انسٹال کریں

اس سے `03-GettingStarted/samples/rust`، چلائیں:

```bash
cargo build --locked
```

## چلائیں

```bash
cargo run --locked
```

سرور stdin پر کلائنٹ کا انتظار کرتا ہے اور stdout کو پروٹوکول کے پیغامات کے لیے مختص رکھتا ہے۔
Stdio معیاری اِن پٹ اور معیاری آؤٹ پٹ کا وہ کنکشن ہے جسے کلائنٹ استعمال کرتا ہے۔
کلائنٹس ہر درخواست میں پروٹوکول کا ورژن اور کلائنٹ کی صلاحیتیں شامل کرتے ہیں،
اس لیے ابتدا کا کوئی ہینڈشیک درکار نہیں۔ کلائنٹ یہ کال کر سکتا ہے `server/discover`
پہلے یہ جاننے کے لیے کہ سرور کن چیزوں کو سپورٹ کرتا ہے، یا کوئی عام درخواست بھیج سکتا ہے، مثلاً
`tools/list` پہلے؛ دونوں درست ہیں۔

## جانچ کریں

```bash
cargo test --locked
```

ٹیسٹ میں حساب، صفر سے تقسیم، اور سرکاری SDK کلائنٹ شامل ہیں جو
سرور کو دریافت کرتا ہے، ٹولز کو متعین ترتیب میں فہرست کرتا ہے، اور ہر ٹول کو کال کرتا ہے۔
صفر سے تقسیم ایک ٹول کی خرابی ہے (`isError: true`)، کامیاب متنی نتیجہ نہیں۔

ماخذ سے بنائے گئے Inspector 2.18.0 CLI کو تیار کرنے کے لیے استعمال کریں
[پہلے سرور کی ہدایات](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
کسی ٹول کال کا معائنہ کرنے کے لیے، جدید پروٹوکول موڈ میں چلائیں:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell میں، `$env:INSPECTOR_CLI` کی جگہ `"$INSPECTOR_CLI"` اور
آخری `\` کی جگہ بیک ٹک لگائیں۔
جمع کا نتیجہ اس پر مشتمل ہونا چاہیے `5`.

## آپ نے کیا سیکھا

stdio کے ذریعے متعدد ٹائپ شدہ ٹولز فراہم کریں اور حساب کی خرابیوں کی واضح اطلاع دیں۔

## اپنی سمجھ جانچیں

جب مقسوم علیہ صفر ہو تو کیا ہوتا ہے؟ ٹول ایک خرابی کا نتیجہ لوٹاتا ہے۔

## مسائل کا حل

اگر سرور نہیں بنتا تو تصدیق کریں کہ Rust اور Cargo انسٹال ہیں اور
آپ نے build کمانڈ اسی ڈائریکٹری میں چلائی ہے۔

## خلاصہ

مقامی سرور حساب کے ٹولز فراہم کرتا ہے اور صفر سے تقسیم کو مسترد کرتا ہے۔

## اگلا مرحلہ

جاری رکھیں [اپنے پہلے کلائنٹ کے ساتھ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->