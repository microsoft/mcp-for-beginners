# Rust Streamable HTTP client

ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

သီးခြား local calculator server တစ်ခုနှင့် Rust client ကို ချိတ်ဆက်အသုံးပြုပါ။

## သင်လေ့လာရမည့်အရာများ

Streamable HTTP မှတစ်ဆင့် MCP tool တစ်ခုကို ရှာဖွေပြီး ခေါ်ယူအသုံးပြုပါ။

## ကြိုတင်လိုအပ်ချက်များ

တရားဝင် Rust SDK `rmcp` 3.12.1 နှင့် sibling server ပါဝင်သည့် repository တစ်ခုလုံးကို clone လုပ်ထားပါ။
ကို အသုံးပြုပါ။
Rust 1.100.1 (edition 2024).
ပြန်လည်လေ့လာပါ [Streamable HTTP သင်ခန်းစာ](../../../README.md).

## -1- Streamable HTTP server ကို စတင်အသုံးပြုပါ

ဤ client directory မှ terminal တစ်ခုကို ဖွင့်ပြီး အောက်ပါအတိုင်း လုပ်ဆောင်ပါ။

```bash
cd ../calculator-httpserver
cargo run --locked
```

server terminal ကို ဖွင့်ထားပါ။ နောက်အဆင့်များအတွက် ဤ client directory တွင် အခြား terminal တစ်ခုကို
ဖွင့်ပါ။

## -2- မှီခိုမှုများကို ထည့်သွင်းပြီး project ကို build လုပ်ပါ

```bash
cargo build --locked
```

## -3- နမူနာကို လုပ်ဆောင်ပါ

```bash
cargo run --locked
```

client သည် `add` ကို စာရင်းပြုစုကာ `Result: 5`ကို ဖော်ပြသည်။ အခြားရှာဖွေမှု
အသေးစိတ်အချက်အလက်များသည် server ပေါ်မူတည်သည်။

မူရင်း endpoint သည် `http://127.0.0.1:8000/mcp`ဖြစ်သည်။ အခြား local
server ကို ရွေးချယ်ရန် ၎င်း၏ URL ကို ပေးပါ။ `cargo run --locked -- http://127.0.0.1:8001/mcp`.

client သည် discovery mode ကို အတိအလင်းရွေးချယ်ထားသည်။ SDK သည် protocol
ဗားရှင်းနှင့် client စွမ်းဆောင်ရည်များကို request တိုင်း၏ `_meta`အပြင် ပုံမှန်
`Mcp-Method` နှင့် `Mcp-Name` headers များကို ပေးပို့သည်။ initialization handshake သို့မဟုတ် session ID
ကို အသုံးမပြုပါ။

## -4- နမူနာကို စမ်းသပ်ပါ

```bash
cargo test --locked
```

စမ်းသပ်မှုသည် ဤ client ကို loopback fixture နှင့် ချိတ်ဆက်လုပ်ဆောင်ပြီး အမှန်တကယ်ရှိသော
request metadata နှင့် headers၊ ရှာဖွေမှု၊ စာရင်းပြုစုခြင်းနှင့် ပေါင်းခြင်းတို့ကို စစ်ဆေးသည်။

## သင်လေ့လာခဲ့သည့်အရာများ

stateless Streamable HTTP မှတစ်ဆင့် tool များကို ရှာဖွေပြီး ခေါ်ယူအသုံးပြုပါ။

## ပြဿနာဖြေရှင်းခြင်း

client ချိတ်ဆက်၍မရပါက sibling server သည် client ထံ ပေးထားသော
URL တွင် လုပ်ဆောင်နေကြောင်းနှင့် port ကို အခြား process က အသုံးမပြုကြောင်း စစ်ဆေးပါ။

## နားလည်မှုကို စစ်ဆေးပါ

HTTP client က server ကို စတင်ပေးသလား။ မပေးပါ။ client ကို မလုပ်ဆောင်မီ server ကို သီးခြား
terminal တစ်ခုတွင် စတင်ပါ။

## အနှစ်ချုပ်

client သည် HTTP မှတစ်ဆင့် calculator server ကို ရှာဖွေပြီး ခေါ်ယူအသုံးပြုသည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->