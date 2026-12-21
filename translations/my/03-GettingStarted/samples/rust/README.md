# Rust ဂဏန်းတွက်စက် နမူနာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤရွေးချယ်နိုင်သော နမူနာသည် [သင်၏ ပထမဆုံး server](../../01-first-server/README.md)
နှင့် တရားဝင် Rust SDK ကို အသုံးပြုထားသည် `rmcp` 3.12.1.

Rust 1.100.1 (edition 2024).

## သင်လေ့လာရမည့်အရာများ

ပြည်တွင်းဂဏန်းတွက်စက်တစ်ခုကို လုပ်ဆောင်ပြီး မမှန်ကန်သော division ကို ၎င်းက မည်သို့တင်ပြကြောင်း ဖော်ထုတ်ပါ။

## ကြိုတင်လိုအပ်ချက်များ

အထက်ပါ ပထမဆုံး server သင်ခန်းစာကို ပြန်လည်ကြည့်ရှုပြီး Rust 1.100.1 ကို အသုံးပြုပါ။ Inspector သည်လည်း
Node.js လိုအပ်သည်။

ဤသည်မှာ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## ထည့်သွင်းပါ

မှ `03-GettingStarted/samples/rust`ကို လုပ်ဆောင်ပါ-

```bash
cargo build --locked
```

## လုပ်ဆောင်ပါ

```bash
cargo run --locked
```

server သည် stdin မှတစ်ဆင့် client ကို စောင့်ဆိုင်းပြီး protocol မက်ဆေ့ချ်များအတွက် stdout ကို အသုံးပြုထားသည်။
Stdio ဆိုသည်မှာ client အသုံးပြုသည့် standard-input နှင့် standard-output ချိတ်ဆက်မှုဖြစ်သည်။
Client များသည် တောင်းဆိုမှုတစ်ခုစီတွင် protocol ဗားရှင်းနှင့် client စွမ်းဆောင်ရည်များကို ထည့်သွင်းပေးသောကြောင့်
စတင်ချိတ်ဆက်မှု လက်ဆွဲနှုတ်ဆက်ခြင်း မလိုအပ်ပါ။ Client တစ်ခုသည် `server/discover`
server က ပံ့ပိုးပေးသည့်အရာများကို သိရှိရန် အရင်ခေါ်နိုင်သည်၊ သို့မဟုတ်
`tools/list` ကို အရင်ပို့နိုင်သည်။ နှစ်မျိုးလုံး မှန်ကန်သည်။

## စမ်းသပ်ပါ

```bash
cargo test --locked
```

စမ်းသပ်မှုများတွင် ဂဏန်းသင်္ချာလုပ်ဆောင်မှုများ၊ သုညဖြင့်စားခြင်းနှင့် server ကို ရှာဖွေသိရှိသည့် တရားဝင် SDK client ပါဝင်သည်၊
ကိရိယာများကို သတ်မှတ်ထားသည့် အစီအစဉ်အတိုင်း စာရင်းပြုစုပြီး ကိရိယာအားလုံးကို ခေါ်ဆိုသည်။
သုညဖြင့်စားခြင်းသည် ကိရိယာအမှားတစ်ခုဖြစ်ပြီး (`isError: true`)အောင်မြင်သော စာသားရလဒ် မဟုတ်ပါ။

source မှ တည်ဆောက်ထားသော Inspector 2.18.0 CLI ကို ပြင်ဆင်ရန်
[ပထမဆုံး server ညွှန်ကြားချက်များ](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ကိရိယာခေါ်ဆိုမှုတစ်ခုကို စစ်ဆေးရန်၊ ခေတ်မီ protocol mode ဖြင့် လုပ်ဆောင်ပါ-

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell တွင် `$env:INSPECTOR_CLI` အစား `"$INSPECTOR_CLI"` ကို အသုံးပြုပြီး
အဆုံးတွင်ရှိသော `\` ကို backtick ဖြင့် အစားထိုးပါ။
ပေါင်းခြင်းရလဒ်တွင် ပါဝင်သင့်သည်မှာ `5`.

## သင်လေ့လာခဲ့သည့်အရာများ

stdio မှတစ်ဆင့် အမျိုးအစားသတ်မှတ်ထားသော ကိရိယာများစွာကို ပံ့ပိုးပြီး တွက်ချက်မှုအမှားများကို ရှင်းလင်းစွာ တင်ပြပါ။

## သင်နားလည်မှုကို စစ်ဆေးပါ

စားကိန်းသည် သုညဖြစ်လျှင် ဘာဖြစ်မည်နည်း။ ကိရိယာက အမှားရလဒ်တစ်ခုကို ပြန်ပေးသည်။

## ပြဿနာဖြေရှင်းခြင်း

server ကို တည်ဆောက်၍မရပါက Rust နှင့် Cargo တို့ကို ထည့်သွင်းထားကြောင်း၊ ထို့အပြင်
တည်ဆောက်ရန် ညွှန်ကြားချက်ကို ဤလမ်းညွှန်ထဲတွင် လုပ်ဆောင်ခဲ့ကြောင်း စစ်ဆေးပါ။

## အကျဉ်းချုပ်

ပြည်တွင်း server သည် ဂဏန်းသင်္ချာကိရိယာများကို ပံ့ပိုးပြီး သုညဖြင့်စားခြင်းကို ငြင်းပယ်သည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [သင်၏ ပထမဆုံး client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->