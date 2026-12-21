# Rust ပထမဆုံးဆာဗာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤနမူနာတွင် တရားဝင် Rust SDK `rmcp` 3.12.1.

ပေါင်းခြင်းကိရိယာတစ်ခုကို ဖော်ပြပေးသည့် ဒေသတွင်း Rust ဆာဗာတစ်ခုကို လုပ်ဆောင်ပါ။

## သင်လေ့လာရမည့်အရာများ

ဆာဗာကို stdio မှတစ်ဆင့် စတင်ပြီး ၎င်း၏ကိရိယာကို စစ်ဆေးပါ။

## လိုအပ်ချက်များ

Rust 1.100.1 ကို အသုံးပြုပါ (edition 2024); ကြည့်ပါ [rustup](https://rustup.rs/). Inspector
command များအတွက်လည်း လိုအပ်သည် [Node.js](https://nodejs.org/).
အောက်ပါ command များကို ဤ directory မှ လုပ်ဆောင်ပါ။
သုံးသပ်ပါ [ပထမဆုံးဆာဗာသင်ခန်းစာ](../../README.md).

## -1- မှီခိုမှုများကို ထည့်သွင်းပြီး ပရောဂျက်ကို build လုပ်ပါ

```bash
cargo build --locked
```

## -2- နမူနာကို လုပ်ဆောင်ပါ

```bash
cargo run --locked
```

ဆာဗာသည် stdio transport ကို အသုံးပြုပြီး stdin တွင် client တစ်ခုကို စောင့်နေသည်။ Cargo သည်
build အချက်အလက်များကို ပြသနိုင်သည်။ ၎င်းကို ရပ်တန့်ရန် `Ctrl+C` ကို နှိပ်ပါ။

## -3- နမူနာကို စမ်းသပ်ပါ

arithmetic၊ တရားဝင် SDK client နှင့် raw protocol စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ-

```bash
cargo test --locked
```

client သည် `server/discover`ကို အသုံးပြုပြီး၊ ထို့နောက် တစ်ခုစီ၏
တောင်းဆိုချက်တွင် `_meta`. initialization handshake မလိုအပ်ပါ။ စမ်းသပ်မှုများက
`resultType`၊ list cache hints နှင့် မထောက်ပံ့သော protocol version ကို ပယ်ချခြင်းတို့ကိုလည်း စစ်ဆေးသည်။

### MCP Inspector 2.18.0 ကို ပြင်ဆင်ပါ

အောက်ပါ command များတွင်
[တရားဝင် Inspector 2.18.0 source](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
မှ build လုပ်ထားသော CLI ကို အသုံးပြုသည်။ ကိုက်ညီသည့် npm package ကို သင့် registry တွင် မရနိုင်ပါက source မှ build လုပ်ပါ။
သီးခြား tools directory တစ်ခုတွင် အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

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

PowerShell တွင် [source-build လမ်းညွှန်](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ကို အသုံးပြုပြီးနောက် သတ်မှတ်ပါ `$env:INSPECTOR_CLI = $inspector`. `$env:INSPECTOR_CLI` အစား
ကို `"$INSPECTOR_CLI"` အောက်တွင် အသုံးပြုပြီး၊ အဆုံးရှိ `\` တစ်ခုစီကို backtick ဖြင့် အစားထိုးပါ။
Inspector command များကို လုပ်ဆောင်မီ Rust နမူနာ directory သို့ ပြန်သွားပါ။
Inspector သည် ဆာဗာ၏ environment ကို စစ်ထုတ်သည်။ session အတွက်သာ Rust
တပ်ဆင်ထားပါက `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`ကို ပို့ပေးပြီး
`CARGO_TARGET_DIR` ကို ထပ်ခါတလဲလဲသုံးသော `-e KEY=VALUE` ရွေးချယ်စရာများဖြင့် အတိအလင်း သတ်မှတ်ပါ `--`.

Inspector သည် ဆာဗာ၏ ကိုယ်ပိုင်မိတ္တူကို စတင်သောကြောင့် အဆင့် 2 မှ ဆာဗာကို ဆက်လက်လည်ပတ်ထားရန် မလိုပါ။
ဖြစ်သော

ကိရိယာများကို စာရင်းပြုစုရန် အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

အောက်ပါ `add` ကိရိယာကို ၎င်း၏ `a` နှင့် `b` နံပါတ်ပါ parameter များဖြင့် တွေ့ရပါမည်။

ကိရိယာကို ခေါ်ဆိုရန် အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ပြန်လာသော tool content တွင် `3` ပါဝင်ပြီး tool error မရှိကြောင်း ဖော်ပြသင့်သည်။

Inspector သည် tool content ကိုသာ ပြသပြီး wire envelope အပြည့်အစုံကို မပြသပါ။ raw
protocol စမ်းသပ်မှုများက သီးခြားစီ အတည်ပြုသည် `resultType: "complete"`.
`--protocol-era modern` ရွေးချယ်မှုသည် discovery-based protocol ကို ရွေးချယ်သည်။

## သင်လေ့လာခဲ့သည့်အရာများ

stdio မှတစ်ဆင့် typed calculator tool ကို ဖော်ပြပြီး ၎င်းကို
ကိုယ်တိုင်ပါဝင်သော MCP request ဖြင့် ရှာဖွေပါ။

## ပြဿနာဖြေရှင်းခြင်း

Inspector သည် ဆာဗာကို စတင်၍မရပါက Rust နှင့် Cargo တို့ ထည့်သွင်းထားကြောင်း
နှင့် `cargo build --locked` ဤ directory တွင် အောင်မြင်စွာ လုပ်ဆောင်နိုင်ကြောင်း စစ်ဆေးပါ။

## သင်နားလည်မှုကို စစ်ဆေးပါ

Inspector လုပ်ဆောင်နိုင်ရန် အဆင့် 2 မှ ဆာဗာကို ဆက်လက်လည်ပတ်ထားဖို့ လိုပါသလား။ မလိုပါ။ ပြထားသည့်
Inspector command များသည် ၎င်းတို့၏ ကိုယ်ပိုင်ဆာဗာကို စတင်သည်။

## အကျဉ်းချုပ်

Inspector သည် ဆာဗာကို စတင်ပြီး ၎င်း၏ ပေါင်းခြင်းကိရိယာကို stdio မှတစ်ဆင့် ခေါ်ဆိုသည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [သင်၏ ပထမဆုံး client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->