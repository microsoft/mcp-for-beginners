# គំរូម៉ាស៊ីនគិតលេខ Rust

មេរៀននេះមានគោលដៅសម្រាប់ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

គំរូស្រេចចិត្តនេះភ្ជាប់មកជាមួយ [ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../../01-first-server/README.md)
ហើយប្រើ SDK ផ្លូវការរបស់ Rust `rmcp` 3.12.1.

ប្រើ Rust 1.100.1 (អេឌីស្យុង 2024).

## អ្វីដែលអ្នកនឹងរៀន

ដំណើរការម៉ាស៊ីនគិតលេខមូលដ្ឋាន ហើយស្វែងយល់ពីរបៀបដែលវារាយការណ៍អំពីការចែកដែលមិនត្រឹមត្រូវ។

## តម្រូវការជាមុន

សូមពិនិត្យមេរៀនអំពីម៉ាស៊ីនមេដំបូងខាងលើ ហើយប្រើ Rust 1.100.1។ Inspector ក៏
តម្រូវឱ្យមាន Node.js ផងដែរ។

នេះជាផ្នែកម៉ាស៊ីនគិតលេខរបស់ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## ដំឡើង

ពី `03-GettingStarted/samples/rust`សូមដំណើរការ៖

```bash
cargo build --locked
```

## ដំណើរការ

```bash
cargo run --locked
```

ម៉ាស៊ីនមេរង់ចាំឱ្យម៉ាស៊ីនភ្ញៀវភ្ជាប់មកតាម stdin ហើយរក្សា stdout សម្រាប់សារពិធីការ។
Stdio គឺជាការតភ្ជាប់តាមបញ្ចូលស្តង់ដារ និងលទ្ធផលស្តង់ដារ ដែលម៉ាស៊ីនភ្ញៀវប្រើ។
ម៉ាស៊ីនភ្ញៀវរួមបញ្ចូលកំណែពិធីការ និងសមត្ថភាពរបស់ម៉ាស៊ីនភ្ញៀវនៅក្នុងសំណើនីមួយៗ
ដូច្នេះ មិនចាំបាច់មានការចាប់ដៃដើម្បីចាប់ផ្ដើមទេ។ ម៉ាស៊ីនភ្ញៀវអាចហៅ `server/discover`
ជាមុនដើម្បីស្វែងយល់ថាម៉ាស៊ីនមេគាំទ្រអ្វីខ្លះ ឬផ្ញើសំណើធម្មតាមួយដូចជា
`tools/list` ជាមុន; ទាំងពីរគឺត្រឹមត្រូវ។

## សាកល្បង

```bash
cargo test --locked
```

ការធ្វើតេស្តគ្របដណ្ដប់លើនព្វន្ត ការចែកនឹងសូន្យ និងម៉ាស៊ីនភ្ញៀវ SDK ផ្លូវការមួយដែល
ស្វែងរកម៉ាស៊ីនមេ រាយឧបករណ៍តាមលំដាប់កំណត់ច្បាស់ និងហៅឧបករណ៍ទាំងអស់។
ការចែកនឹងសូន្យគឺជាកំហុសរបស់ឧបករណ៍ (`isError: true`)មិនមែនជាលទ្ធផលអត្ថបទដែលជោគជ័យទេ។

រៀបចំ CLI របស់ Inspector 2.18.0 ដែលបានបង្កើតពីកូដប្រភព ដោយប្រើ
[ការណែនាំអំពីម៉ាស៊ីនមេដំបូង](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ដើម្បីពិនិត្យការហៅឧបករណ៍ សូមដំណើរការក្នុងរបៀបពិធីការទំនើប៖

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ក្នុង PowerShell សូមប្រើ `$env:INSPECTOR_CLI` ជំនួសឱ្យ `"$INSPECTOR_CLI"` ហើយ
ជំនួស `\` នៅខាងចុងដោយសញ្ញា backtick។
លទ្ធផលបូកគួរតែមាន `5`.

## អ្វីដែលអ្នកបានរៀន

បង្ហាញឧបករណ៍ច្រើនប្រភេទតាម stdio ហើយរាយការណ៍កំហុសក្នុងការគណនាឱ្យច្បាស់លាស់។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើមានអ្វីកើតឡើងនៅពេលតួចែកស្មើសូន្យ? ឧបករណ៍នឹងត្រឡប់លទ្ធផលជាកំហុស។

## ការដោះស្រាយបញ្ហា

ប្រសិនបើម៉ាស៊ីនមេមិនអាចបង្កើតបាន សូមពិនិត្យថាបានដំឡើង Rust និង Cargo ហើយថា
អ្នកបានដំណើរការពាក្យបញ្ជាបង្កើតនៅក្នុងថតនេះ។

## សេចក្តីសង្ខេប

ម៉ាស៊ីនមេមូលដ្ឋានបង្ហាញឧបករណ៍នព្វន្ត និងបដិសេធការចែកនឹងសូន្យ។

## បន្ទាប់ទៀត

បន្តទៅកាន់ [ម៉ាស៊ីនភ្ញៀវដំបូងរបស់អ្នក](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->