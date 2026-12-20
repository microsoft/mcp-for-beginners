# ကျောက်-စက္ကူ-ကတ်ကြေး အက်ပ် assignment

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤသည် stdio starter ဖြစ်ပြီး အခြား project တစ်ခုအပေါ် ကူးထည့်ရန် ဖိုင်အစုတစ်ခု မဟုတ်ပါ။

## သင်ယူရမည့်အရာများ

MCP App တစ်ခုရှိ tool ရလဒ်ကို ပြသပုံကို တိုးချဲ့ပါ။

## ကြိုတင်လိုအပ်ချက်များ

ပြန်လည်လေ့လာပါ [MCP Apps သင်ခန်းစာ](../../README.md) နှင့် Node.js 26.14.0 LTS ကို အသုံးပြုပါ
repository တစ်ခုလုံးကို clone လုပ်ထားပြီးဖြစ်ရပါမည်။

## တည်ဆောက်ပြီး စတင်အသုံးပြုခြင်း

ဤ directory မှ—

```sh
cd my-app
npm ci
npm run build
```

မှ `my-app`တွင်၊ ခေတ်မီ MCP Apps အသုံးပြုနိုင်သော host တစ်ခုကို server စတင်စေရန် စီစဉ်ပါ
ဖြင့် `node --import tsx main.ts`တွင်၊ Inspector ကို အသုံးပြုပြီး စတင်ကာ ခေါ်ဆိုပါ—

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

ရလဒ်တွင် အနိုင်၊ အရှုံး သို့မဟုတ် သရေဟု ဖော်ပြမည်ဖြစ်ပြီး server ၏ ရွေးချယ်မှုသည် ကျပန်းဖြစ်သည်။
Host သို့မဟုတ် Inspector သည် standard input နှင့် output မှတစ်ဆင့် server ကို စတင်သည်
(stdio)ဖြစ်သောကြောင့် ထိုချိတ်ဆက်မှုအတွက် သီးခြား `npm start` တစ်ခုကို မစတင်ပါနှင့်။

## အက်ပ်ကို တိုးချဲ့ပါ

သည် `play-rps` တွဲဖက်ထည့်သွင်းထားသော `ui://get-time/mcp-app.html` resource သို့ ချိတ်ဆက်ပေးသည်။
ရလဒ်ပြသပုံကို တိုးချဲ့ပါ `src/mcp-app.ts`တွင်၊ ထို့နောက် ပြန်လည်တည်ဆောက်ပါ။
[HTTP ဥပမာအပြည့်အစုံ](../../code/typescript/README.md) ကို အသုံးပြုပြီး
desktop stdio host ကို စီစဉ်မည့်အစား ထည့်သွင်းထားသော browser host သို့ ချိတ်ဆက်ပါ။

## ပြဿနာဖြေရှင်းခြင်း

UI resource ကို မဖွင့်နိုင်ပါက `my-app` မှ ပြန်လည်တည်ဆောက်၍ ၎င်း၏ HTML ကို ဖန်တီးပါ။
သင့် registry မှ Inspector ကို install လုပ်၍မရပါက
[source-build နည်းလမ်းကို ကြည့်ပါ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## နားလည်မှုကို စစ်ဆေးပါ

ဤ stdio starter တွင် browser host ပါဝင်ပါသလား။ မပါဝင်ပါ။ ချိတ်ဆက်ထားသော HTTP
ဥပမာနှင့် ၎င်း၏ host ကို အသုံးပြုပြီး browser တွင် စမ်းသပ်ပါ။

## အနှစ်ချုပ်

Host သည် `play-rps` နှင့် ချိတ်ဆက်ထားသော app resource ကို ပြသပေးသည်။

## နောက်တစ်ဆင့်

သင်၏ပြောင်းလဲမှုများကို [HTTP ဥပမာအပြည့်အစုံနှင့် နှိုင်းယှဉ်ပါ](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->