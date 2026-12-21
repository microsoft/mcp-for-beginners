# Rust ক্যালকুলেটর নমুনা

এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই ঐচ্ছিক নমুনাটি সহায়ক [আপনার প্রথম সার্ভারের](../../01-first-server/README.md)
এবং এতে অফিসিয়াল Rust SDK `rmcp` 3.12.1.

Rust 1.100.1 ব্যবহার করুন (edition 2024).

## আপনি যা শিখবেন

একটি স্থানীয় ক্যালকুলেটর চালান এবং এটি কীভাবে অবৈধ ভাগের কথা জানায় তা শনাক্ত করুন।

## পূর্বশর্ত

উপরের প্রথম-সার্ভার পাঠটি পর্যালোচনা করুন এবং Rust 1.100.1 ব্যবহার করুন। Inspector-এরও
Node.js প্রয়োজন।

এখানে ক্যালকুলেটরের অংশটি রয়েছে [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## ইনস্টল

থেকে `03-GettingStarted/samples/rust`চালান:

```bash
cargo build --locked
```

## চালান

```bash
cargo run --locked
```

সার্ভারটি stdin-এ কোনো ক্লায়েন্টের অপেক্ষা করে এবং প্রোটোকল বার্তার জন্য stdout সংরক্ষিত রাখে।
Stdio হলো ক্লায়েন্টের ব্যবহৃত স্ট্যান্ডার্ড-ইনপুট ও স্ট্যান্ডার্ড-আউটপুট সংযোগ।
ক্লায়েন্টরা প্রতিটি অনুরোধে প্রোটোকল সংস্করণ এবং ক্লায়েন্টের সক্ষমতাগুলো অন্তর্ভুক্ত করে,
তাই কোনো ইনিশিয়ালাইজেশন হ্যান্ডশেকের প্রয়োজন নেই। ক্লায়েন্ট প্রথমে `server/discover`
সার্ভারটি কী সমর্থন করে তা জানতে, অথবা এমন একটি সাধারণ অনুরোধ পাঠাতে পারে, যেমন
`tools/list` আগে; দুটিই বৈধ।

## পরীক্ষা

```bash
cargo test --locked
```

পরীক্ষাগুলোতে গাণিতিক হিসাব, শূন্য দিয়ে ভাগ এবং একটি অফিসিয়াল SDK ক্লায়েন্ট অন্তর্ভুক্ত রয়েছে, যা
সার্ভারটি শনাক্ত করে, নির্ধারিত ক্রমে টুলগুলোর তালিকা দেখায় এবং প্রতিটি টুল চালায়।
শূন্য দিয়ে ভাগ করলে টুল ত্রুটি হয় (`isError: true`), সফল টেক্সট ফলাফল নয়।

সোর্স থেকে তৈরি Inspector 2.18.0 CLI প্রস্তুত করুন, ব্যবহার করে
[প্রথম সার্ভারের নির্দেশনাগুলো](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
টুল কল পরীক্ষা করতে আধুনিক প্রোটোকল মোডে চালান:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell-এ, এর বদলে `$env:INSPECTOR_CLI` ব্যবহার করুন `"$INSPECTOR_CLI"` এবং
শেষের `\` একটি ব্যাকটিক দিয়ে প্রতিস্থাপন করুন।
যোগের ফলাফলে থাকা উচিত `5`.

## আপনি যা শিখেছেন

stdio-র মাধ্যমে একাধিক টাইপযুক্ত টুল প্রকাশ করুন এবং হিসাবের ত্রুটিগুলো স্পষ্টভাবে জানান।

## আপনার বোধগম্যতা যাচাই করুন

ভাজক শূন্য হলে কী ঘটে? টুলটি একটি ত্রুটির ফলাফল ফেরত দেয়।

## সমস্যা সমাধান

সার্ভারটি বিল্ড না হলে, Rust ও Cargo ইনস্টল করা আছে কি না এবং
আপনি এই ডিরেক্টরিতে বিল্ড কমান্ডটি চালিয়েছেন কি না তা পরীক্ষা করুন।

## সারাংশ

স্থানীয় সার্ভারটি গাণিতিক টুলগুলো প্রকাশ করে এবং শূন্য দিয়ে ভাগ প্রত্যাখ্যান করে।

## এরপর কী

এগিয়ে যান [আপনার প্রথম ক্লায়েন্টের সঙ্গে](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->