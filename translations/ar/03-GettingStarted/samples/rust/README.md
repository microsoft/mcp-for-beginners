# عينة آلة حاسبة بلغة Rust

يستهدف هذا الدرس [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ترافق هذه العينة الاختيارية [درس خادمك الأول](../../01-first-server/README.md)
وتستخدم حزمة SDK الرسمية لـ Rust `rmcp` 3.12.1.

استخدم Rust 1.100.1 (الإصدار 2024).

## ما ستتعلمه

شغّل آلة حاسبة محلية وتعرّف على كيفية الإبلاغ عن القسمة غير الصالحة.

## المتطلبات الأساسية

راجع درس الخادم الأول أعلاه واستخدم Rust 1.100.1. كما يتطلب Inspector
Node.js.

إليك جزء الآلة الحاسبة من [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## التثبيت

من `03-GettingStarted/samples/rust`، شغّل:

```bash
cargo build --locked
```

## التشغيل

```bash
cargo run --locked
```

ينتظر الخادم اتصال عميل عبر stdin، ويُبقي stdout مخصصًا لرسائل البروتوكول.
Stdio هو اتصال الإدخال القياسي والإخراج القياسي الذي يستخدمه العميل.
تتضمن الطلبات من العملاء إصدار البروتوكول وإمكانات العميل،
لذلك لا حاجة إلى مصافحة تهيئة. ويمكن للعميل استدعاء `server/discover`
أولًا لمعرفة ما يدعمه الخادم، أو إرسال طلب عادي مثل
`tools/list` أولًا؛ وكلاهما صالح.

## الاختبار

```bash
cargo test --locked
```

تغطي الاختبارات العمليات الحسابية والقسمة على صفر وعميلًا لحزمة SDK الرسمية يتولى
اكتشاف الخادم وسرد الأدوات بترتيب حتمي واستدعاء كل أداة.
القسمة على صفر خطأ في الأداة (`isError: true`)، وليست نتيجة نصية ناجحة.

جهّز واجهة Inspector 2.18.0 CLI المبنية من المصدر باتباع
[تعليمات الخادم الأول](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
لفحص استدعاء أداة، شغّل في وضع البروتوكول الحديث:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

في PowerShell، استخدم `$env:INSPECTOR_CLI` بدلًا من `"$INSPECTOR_CLI"` و
استبدل المحرف الأخير `\` بشرطة مائلة عكسية.
ينبغي أن تتضمن نتيجة الجمع `5`.

## ما تعلمته

إتاحة عدة أدوات ذات أنواع محددة عبر stdio والإبلاغ صراحةً عن أخطاء الحساب.

## تحقق من فهمك

ماذا يحدث عندما يكون المقسوم عليه صفرًا؟ تُرجع الأداة نتيجة خطأ.

## استكشاف الأخطاء وإصلاحها

إذا لم يُبنَ الخادم، فتحقق من تثبيت Rust وCargo ومن أنك
شغّلت أمر البناء في هذا المجلد.

## الملخص

يتيح الخادم المحلي أدوات حسابية ويرفض القسمة على صفر.

## ما الخطوة التالية

تابع مع [عميلك الأول](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->