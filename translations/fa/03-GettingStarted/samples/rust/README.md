# نمونهٔ ماشین‌حساب Rust

این درس برای [مشخصات MCP، نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این نمونهٔ اختیاری همراهِ [نخستین سرور شما](../../01-first-server/README.md)
است و از SDK رسمی Rust استفاده می‌کند `rmcp` 3.12.1.

از Rust 1.100.1 استفاده کنید (نسخهٔ ۲۰۲۴).

## آنچه خواهید آموخت

یک ماشین‌حساب محلی را اجرا کنید و ببینید چگونه تقسیم نامعتبر را گزارش می‌کند.

## پیش‌نیازها

درس نخستین سرور در بالا را مرور کنید و از Rust 1.100.1 استفاده کنید. Inspector همچنین
به Node.js نیاز دارد.

این هم بخش ماشین‌حسابِ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## نصب

از `03-GettingStarted/samples/rust`، اجرا کنید:

```bash
cargo build --locked
```

## اجرا

```bash
cargo run --locked
```

سرور منتظر می‌ماند تا کارخواهی از طریق stdin متصل شود و stdout را برای پیام‌های پروتکل نگه می‌دارد.
Stdio اتصالی از طریق ورودی استاندارد و خروجی استاندارد است که کارخواه از آن استفاده می‌کند.
کارخواه‌ها نسخهٔ پروتکل و قابلیت‌های کارخواه را در هر درخواست می‌فرستند،
بنابراین نیازی به دست‌دهی اولیه نیست. کارخواه می‌تواند `server/discover`
ابتدا برای آگاهی از قابلیت‌های پشتیبانی‌شدهٔ سرور فراخوانی کند، یا درخواستی معمولی مانند
`tools/list` را ابتدا بفرستد؛ هر دو معتبرند.

## آزمایش

```bash
cargo test --locked
```

آزمایش‌ها عملیات حسابی و تقسیم بر صفر را پوشش می‌دهند و از یک کارخواه رسمی SDK استفاده می‌کنند که
سرور را شناسایی می‌کند، ابزارها را با ترتیبی قطعی فهرست می‌کند و هر ابزار را فراخوانی می‌کند.
تقسیم بر صفر یک خطای ابزار است (`isError: true`)، نه یک نتیجهٔ متنیِ موفق.

رابط خط فرمان Inspector 2.18.0 را که از کد منبع ساخته شده است، با استفاده از
[دستورالعمل‌های ساخت نخستین سرور](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
برای بررسی یک فراخوانی ابزار، آن را در حالت پروتکل مدرن اجرا کنید:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

در PowerShell، از `$env:INSPECTOR_CLI` به‌جای `"$INSPECTOR_CLI"` استفاده کنید و
بخش انتهاییِ `\` را با یک بک‌تیک جایگزین کنید.
نتیجهٔ جمع باید شامل `5`.

## آنچه آموختید

چند ابزار نوع‌دار را از طریق stdio در دسترس قرار دهید و خطاهای محاسباتی را صریح گزارش کنید.

## درک خود را بیازمایید

اگر مقسوم‌علیه صفر باشد چه اتفاقی می‌افتد؟ ابزار یک نتیجهٔ خطا برمی‌گرداند.

## عیب‌یابی

اگر سرور ساخته نمی‌شود، بررسی کنید که Rust و Cargo نصب شده باشند و
فرمان ساخت را در این پوشه اجرا کرده باشید.

## خلاصه

سرور محلی ابزارهای حسابی را در دسترس قرار می‌دهد و تقسیم بر صفر را رد می‌کند.

## گام بعدی

با [نخستین کارخواه خود](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->