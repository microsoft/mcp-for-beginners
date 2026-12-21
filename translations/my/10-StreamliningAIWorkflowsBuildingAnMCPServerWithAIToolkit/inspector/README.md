# Workshop ဆာဗာများကို စစ်ဆေးပါ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector သည် ဆာဗာတစ်ခု၏ လုပ်ဆောင်နိုင်စွမ်းများကို စာရင်းပြုစု၍ ခေါ်ယူရန် ရွေးချယ်အသုံးပြုနိုင်သော client ဖြစ်သည်။ ၎င်းကို
နှင့်အတူ [Labs 2–4](../README.md#learning-path) တွင်၊
module ၏ Python ပတ်ဝန်းကျင်ကို တပ်ဆင်ပြီးနောက် အသုံးပြုပါ။ Inspector အတွက် **2.18.0**,
Node.js **26.14.0 LTS**, ၊ Git နှင့် source repository၊ npm တို့ကို အသုံးပြုခွင့် လိုအပ်သည်။
Inspector ကို Python ဆာဗာများ၏ runtime dependency များနှင့် သီးခြားထားပါ။
ဤလုပ်ထုံးလုပ်နည်းတွင် ပြောင်းလဲ၍မရသော revision တွင်ရှိသည့် တရားဝင် source ကို အသုံးပြုသည်
`20660ba5501e9a2637f46301782fdb4c595cad7e`၊ tag အဖြစ် သတ်မှတ်ထားသော `2.18.0`.

ဤ source မှ build လုပ်ခြင်းဖြင့် ကိုက်ညီသော Inspector package ကို registry တွင် ရရှိနိုင်မှုအပေါ် မှီခိုစရာ မလိုပါ။
dependency စစ်ဆေးမှု သို့မဟုတ် တပ်ဆင်မှု မအောင်မြင်ပါက
Inspector အဟောင်းကို အစားထိုးအသုံးပြုမည့်အစား ဆက်မလုပ်မီ ထိုပြဿနာကို ဖြေရှင်းပါ။

## တရားဝင် CLI ကို Build လုပ်ပါ

PowerShell တွင် Module 10 လမ်းညွှန်မှ လုပ်ဆောင်ပါ။ သင့် Windows checkout သည်
အများဆုံး path အရှည်ကန့်သတ်ချက်နီးပါးသို့ ရောက်ပါက checkout အတွက် path တိုတိုကို သုံးပါ။

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

မျှော်လင့်ရမည့်ရလဒ်မှာ `2.18.0`ဖြစ်သည်။ Source revision ကို မပြောင်းလဲဘဲ ထားသည်။ တိကျစွာ သတ်မှတ်ထားသော local
dependency override များသည် workshop ၏ ပြောင်းလဲ၍မရသော တရားဝင် cross-spawn
7.1.1 source pin နှင့် shell-quote pin တို့ကို ထိန်းသိမ်းပြီး minimatch ကို အပ်ဒိတ်လုပ်သည်။ ကန့်သတ်ထားသော
lock update သည် ၎င်းတို့၏ artifact integrity ကို မှတ်တမ်းတင်ပြီးနောက် `npm ci`လုပ်ဆောင်သည်။ ရရှိလာသော
local lockfile ကို ထိန်းသိမ်းပါ။ တပ်ဆင်မှုများတွင် lifecycle script များကို ပိတ်ထားသည်။ Build လုပ်ခြင်းသည်
ပြန်လည်စစ်ဆေးပြီးမှ လုပ်ဆောင်ရမည့် အဆင့်ဖြစ်သည်။ `npm audit fix` ကို မလုပ်ဆောင်ပါနှင့်၊ setup အောင်မြင်စေရန် integrity စစ်ဆေးမှုများကိုလည်း
လျှော့မချပါနှင့်။ audit မအောင်မြင်ခြင်း သို့မဟုတ် မရရှိနိုင်ခြင်းသည် ပြန်လည်စစ်ဆေးရန် လိုအပ်သည်၊ အားလုံးအောင်မြင်ကြောင်း အတည်ပြုချက်မဟုတ်ပါ။
တရားဝင် registry ကို ဆက်သွယ်၍မရပါက ခွင့်ပြုထားသော npm registry ကို
အသုံးပြုပါ။

## stdio ဖြင့် lab သုံးခုလုံးကို စမ်းသပ်ပါ

သတ်မှတ်ပါ `$python` အဖြစ် [module validation ပတ်ဝန်းကျင်](../README.md#install-and-test-the-complete-module).
ဤ documentation လမ်းညွှန်မှ မဟုတ်ဘဲ `inspector` Module 10 မှ လုပ်ဆောင်ပါ။

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

ခေတ်သစ် version တွင် `server/discover`ကို အသုံးပြုပြီး `initialize`ကို မသုံးပါ။ Browser
ရလဒ်တွင် `MCP browser lesson`ပါဝင်ရမည်ဖြစ်ပြီး weather ရလဒ်တွင်
Seattle အတွက် ဖန်တီးထားသော ရာသီဥတုဒေတာဖြစ်ကြောင်း ဖော်ပြရမည်။ Inspector သည် CLI ရလဒ်များကို ပုံစံတူညီအောင် ပြုလုပ်ပြီး wire envelope ၏
`resultType: "complete"`ကို ချန်လှပ်နိုင်သည်။ SDK အစစ်ဖြင့် စမ်းသပ်မှုများက ထို raw field ကို စစ်ဆေးသည်။
Git/editor နမူနာသည်
ဘေးထွက်သက်ရောက်မှုများကို ခွင့်မပြုဘဲ tool များကိုသာ ရည်ရွယ်ချက်ရှိရှိ စာရင်းပြုစုထားသည်။ ၎င်း၏
[သီးခြားခွဲထားသော စမ်းသပ်မှုများသည်](../lab4/code/github_mcp_server/README.md#debug-and-test)
ယာယီ fixture တစ်ခုကို အမှန်တကယ် clone လုပ်ခြင်းနှင့် editor စတင်ခေါ်ယူမှုကို မှတ်တမ်းတင်ခြင်းတို့ကို စမ်းသပ်သည်။

## Streamable HTTP ကို စမ်းသပ်ပါ

စာရွက်စာတမ်းတွင် ဖော်ပြထားသော `http` command ကို အသုံးပြုပြီး တစ်ကြိမ်လျှင် ဆာဗာတစ်ခုတည်းကို စတင်ပါ။ အခြား
terminal တစ်ခုတွင် Module 10 သို့ ပြန်သွားပြီး `$inspector` နှင့် `$modern` တို့ကို ထပ်မံသတ်မှတ်ပြီးနောက်
အောက်ပါအတိုင်း လုပ်ဆောင်ပါ။

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

browser၊ weather နှင့် Git/editor ဆာဗာများအတွက်လည်း ထပ်လုပ်ပါ။ ၎င်း၏ port ကို ပြန်မသုံးမီ listener တစ်ခုချင်းစီကို
ရပ်ပါ။
[real-SDK HTTP စမ်းသပ်မှုများတွင်](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)routing header များနှင့် metadata ကို စစ်ဆေးပါ။ HTTP 200 တုံ့ပြန်ချက်တစ်ခုတည်းဖြင့်
protocol နှင့် ကိုက်ညီကြောင်း မသက်သေပြနိုင်ပါ။

## ရွေးချယ်နိုင်သော web UI နှင့် မြင်ကွင်းပိုင်းဆိုင်ရာ debugging

အထက်ပါ CLI သီးသန့် build တွင် web UI သို့မဟုတ် launcher မပါဝင်ပါ။ ၎င်းတို့ကို
အတည်ပြုထားသည့် source တစ်ခုတည်းမှ build လုပ်ရန် ၎င်းတို့၏ subproject များကို တပ်ဆင်ပြီး upstream
build script များကို လုပ်ဆောင်ပါ။

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Inspector က ပြသသော token အပါအဝင် local URL အပြည့်အစုံကို ဖွင့်ပါ။
token နှင့် proxy ကို လျှို့ဝှက်ထားပြီး loopback
endpoint သို့ ချိတ်ဆက်ပါ၊ လုပ်ဆောင်နိုင်စွမ်းများကို စာရင်းပြုစုကာ fixture tool ကို ခေါ်ယူပါ။
Inspector authentication ကို မပိတ်ပါနှင့်၊ proxy ကိုလည်း အများပြည်သူသို့ ဖွင့်မထားပါနှင့်။

npm က ထိုလမ်းညွှန်ကို သီးခြား project အဖြစ် သတ်မှတ်သောကြောင့် web override များသည်
root override များနှင့် သီးခြားဖြစ်သည်။ ရွေးချယ်နိုင်သော UI ကို အသုံးမပြုနိုင်ပါက
အထက်ပါ CLI command များကို သုံးပါ။ ပြီးဆုံးသည့်အခါ launcher နှင့် ဆာဗာကို ရပ်ပါ။

## ပြဿနာဖြေရှင်းခြင်း

- source revision ကွဲပြားနေပါက ရပ်ပြီး tag နှင့် network source ကို စစ်ဆေးပါ။
- တပ်ဆင်မှု သို့မဟုတ် audit မအောင်မြင်ပါက ဖော်ပြထားသော dependency သို့မဟုတ် registry
  အမှားကို စစ်ဆေးပါ။ စစ်ဆေးမှုများကို ကျော်မလုပ်ပါနှင့်။
- client သည် HTTP ဖြင့် ချိတ်ဆက်၍မရပါက ဆာဗာ လည်ပတ်နေကြောင်းနှင့် ပြသထားသော
  URL ကို အသုံးပြုနေကြောင်း၊ port ကို အခြားလုပ်ငန်းစဉ်က အသုံးမပြုနေကြောင်း စစ်ဆေးပါ။

သို့ ပြန်သွားပါ [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md)သို့မဟုတ်
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->