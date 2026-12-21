# JavaScript နှင့် TypeScript ပရိုတိုကော စစ်ဆေးမှုများ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## သင်လေ့လာရမည့်အရာများ

ဤရွေးချယ်နိုင်သော အလယ်အလတ်အဆင့် ကိုးကားချက်ကို
[စမ်းသပ်ခြင်းနှင့် အမှားရှာဖွေပြင်ဆင်ခြင်း](../../08-testing/README.md).
တပ်ဆင်မှုအချိန်ကို မပါဝင်စေဘဲ ထိုသင်ခန်းစာ၏ ၄၅–၉၀ မိနစ်ခန့် ကြာမြင့်မည့် ခန့်မှန်းချက်တွင် ဤအပိုင်းလည်း ပါဝင်သည်။
နမူနာစမ်းသပ်မှုများကို လုပ်ဆောင်ပြီးနောက် ဆာဗာများက မှန်ကန်စွာ တုံ့ပြန်ခြင်းရှိမရှိ စစ်ဆေးကာ
တကယ့် MCP client တစ်ခုနှင့် ချိတ်ဆက်ကြည့်ပါ။

## ကြိုတင်လိုအပ်ချက်များ

အောက်ပါသင်ခန်းစာကို ပြီးမြောက်အောင် လုပ်ဆောင်ပါ [TypeScript ပထမဆာဗာ](../../01-first-server/solution/typescript/README.md).
tools၊ resources နှင့် prompts အကြောင်း ပြန်လည်လေ့လာလိုပါက
[အခြေခံသဘောတရားများ](../../../01-CoreConcepts/README.md).
Node.js 26.14.0 LTS နှင့် npm ကို အသုံးပြုပါ။ အောက်ပါ command များသည် Bash ကို အသုံးပြုသည် (Windows တွင်
Git Bash) repository root မှ။ [Module 02](../../../02-Security/README.md)
authentication နမူနာများကို မလုပ်ဆောင်မီ ဖတ်ရှုပါ။ စမ်းသပ်မှုများအတွက် တကယ့်အထောက်အထားများ မလိုအပ်ပါ။

## စစ်ဆေးမှုများ အလုပ်လုပ်ပုံ

နမူနာတစ်ခုစီတွင် ကိုယ်ပိုင် dependencies များရှိသည်။ မျှဝေသုံး runner သည် SDK 2.4.0 ကို
အခြားမိတ္တူတစ်ခု ထပ်မံတပ်ဆင်မည့်အစား first-server နမူနာမှ import လုပ်သည်။ Node
adapter သည် 2.1.2 ဖြစ်ပြီး MCP Apps extension ကို အသုံးပြုသည့် နမူနာများတွင် 2.0.4 ကို သတ်မှတ်ထားသည်။

## အဆင့် ၁: တပ်ဆင်ပြီး build လုပ်ပါ

build မလုပ်မီ lockfile တစ်ခုစီတွင် သတ်မှတ်ထားသော package များကို အတိအကျ တပ်ဆင်ပါ။ အပေါ်ဆုံး
[MCP Apps](../../15-mcp-apps/README.md) launcher ကိုလည်း build လုပ်သည် `my-app` ထို့ကြောင့် နှစ်ခုစလုံးအတွက်
package များကို အရင်တပ်ဆင်ထားရမည်။ ဤ block ကို Bash တွင် လုပ်ဆောင်ပါ-

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## အဆင့် ၂: နမူနာတစ်ခုချင်းစီကို စမ်းသပ်ပါ

repository root မှ နမူနာများ၏ ကိုယ်ပိုင်စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ-

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## အဆင့် ၃: ဆာဗာများကို အတူတကွ စမ်းသပ်ပါ

မျှဝေသုံး ပရိုတိုကောစမ်းသပ်မှုအစုံကို repository root မှ တစ်ကြိမ် လုပ်ဆောင်ပါ-

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Node ၏ နောက်ဆုံးစမ်းသပ်မှုအကျဉ်းချုပ်တွင် မအောင်မြင်မှု သုညဖြစ်ကြောင်း စစ်ဆေးပါ။ runner က
SDK package မရှိကြောင်း သို့မဟုတ် `build/index.js`ရှိကြောင်း ဖော်ပြပါက၊ အမှားက အမည်ဖော်ပြထားသော
နမူနာကို စစ်ဆေးပါ။ အဆင့် ၁ ရှိ loop နှစ်ခုလုံးကို အပြီးလုပ်ပြီးမှ အဆင့် ၃ ကို ထပ်မံလုပ်ဆောင်ပါ။

runner သည် standard input နှင့် output ကို အသုံးပြုသော ဆာဗာကိုးခုကို စတင်လုပ်ဆောင်သည် (stdio),
HTTP ပစ်မှတ်သုံးခုနှင့် MCP Apps အတွက် စမ်းသပ် host တစ်ခုတို့ကိုလည်း လုပ်ဆောင်သည်။ ၎င်း၏ client များသည်
`2026-07-28` ဗားရှင်းအဟောင်းသို့ ပြန်မဆုတ်ဘဲ သတ်မှတ်ထားသော revision ကို အသုံးပြုသည်။ ၎င်းတို့သည် လုပ်ဆောင်ချက်များကို ရှာဖွေ၊
tools များကို စာရင်းပြုစု၍ ခေါ်ဆိုကာ resources၊ templates နှင့် prompts များကို ရနိုင်သည့်နေရာတွင် ဖတ်ရှုသည်
အခြားစစ်ဆေးမှုများက မက်ဆေ့ချ်များကို တိုက်ရိုက်စစ်ဆေးသည်။ ဥပမာ၊
မပံ့ပိုးသော ဗားရှင်းတစ်ခုအတွက် `-32022` နှင့် မရှိသော resource တစ်ခုအတွက် `-32602`.

တူညီသော စမ်းသပ်မှုအစုံသည် သီးခြားရပ်တည်နိုင်သော အမှန်တကယ်
`02-client/client_example_typescript.ts`ကို transpile လုပ်ပြီး လုပ်ဆောင်သည့်အပြင် build လုပ်ထားသော အခြေခံ
client ကိုလည်း လုပ်ဆောင်သည်။

HTTP စစ်ဆေးမှုများတွင် routing header များ၊ local Host နှင့် Origin စစ်ဆေးမှုများ၊
authentication မအောင်မြင်မှုများနှင့် အောက်ပါမှ token စစ်ဆေးမှုများ ပါဝင်သည်
[ရိုးရှင်းသော authentication](../../11-simple-auth/README.md):
scope၊ user၊ issuer၊ audience နှင့် သက်တမ်းကုန်ဆုံးချိန်တို့ကို စစ်ဆေးသည်။ ထို့အပြင်
ပရိုတိုကော session header များ မရှိကြောင်း စစ်ဆေးပြီး သီးခြားရပ်တည်နိုင်သော
GET stream မရှိကြောင်း အတည်ပြုသည်။
JWT လေ့ကျင့်ခန်းတွင် ချိတ်ဆက်မှုအခြေအနေကို မသုံးဘဲ အတိအလင်း ပေးထားသော ဖိုင်အမည်များကို အသုံးပြုသည်။
သီးခြားရပ်တည်နိုင်သော JWT လက်တွေ့လေ့ကျင့်ခန်းသည် MCP ဆာဗာမဟုတ်ဘဲ token လက်မှတ်ထိုးခြင်း လေ့ကျင့်ခန်းဖြစ်သည်။

model-client စမ်းသပ်မှုများတွင် တကယ့် MCP ဆာဗာကို လုပ်ဆောင်ထားစဉ် provider ကို အတုယူသည်။
cloud အထောက်အထားများ၊ deployment သို့မဟုတ် အခကြေးငွေပေးရသော ဝန်ဆောင်မှုများ မလိုအပ်ပါ။
Browser ပေါ်တွင် ပြသမှု၊ တိုက်ရိုက် provider ခေါ်ဆိုမှုများ၊ ပြင်ပ editor ပေါင်းစည်းမှုများနှင့်
container/cloud deployment တို့ကို သီးခြားစစ်ဆေးရန် လိုအပ်သည်။

## Inspector

Inspector 2.18.0 ကို အသုံးပြုပါ `--protocol-era modern`ဤဗားရှင်းအတွက် registry က 404 ပြန်ပေးပါက
အဟောင်း package တစ်ခုကို အစားထိုးအသုံးပြုမည့်အစား
[တရားဝင် release ကို](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
build လုပ်ပါ။ SDK စမ်းသပ်မှုများသည် Inspector ကို လုပ်ဆောင်စမ်းသပ်ခြင်း မဟုတ်ပါ။

Inspector သည် ပြသသည့် output ကို ရိုးရှင်းအောင် ပြုလုပ်ပေးသည်။ မျှဝေသုံး စမ်းသပ်မှုများကလည်း
မူရင်းပရိုတိုကော မက်ဆေ့ချ်များရှိ field များကို စစ်ဆေးသည်။

## နားလည်မှုကို စစ်ဆေးပါ

model-client စမ်းသပ်မှုအောင်မြင်ခြင်းက သင်၏ တိုက်ရိုက် provider ကို ပြင်ဆင်ပြီးဖြစ်ကြောင်း ဆိုလိုပါသလား။
မဆိုလိုပါ။ model တုံ့ပြန်ချက်ကို အတုယူထားခြင်းဖြစ်သည်။ client သည် တကယ့် local
MCP ဆာဗာကို ဆက်လက်ခေါ်ဆိုသည်။

## အနှစ်ချုပ်နှင့် နောက်တစ်ဆင့်

သီးသန့်စမ်းသပ်မှုများက နမူနာတစ်ခုချင်းစီကို စစ်ဆေးသည်။ မျှဝေသုံး စမ်းသပ်မှုအစုံက
client များနှင့် ဆာဗာများ ဖလှယ်သည့် မက်ဆေ့ချ်များကို စစ်ဆေးသည်။ ပြန်သွားပြီး
[စမ်းသပ်ခြင်းနှင့် အမှားရှာဖွေပြင်ဆင်ခြင်း](../../08-testing/README.md) သင်ကိုယ်တိုင် စမ်းသပ်မှုများ စီစဉ်ရန် အသုံးပြုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->