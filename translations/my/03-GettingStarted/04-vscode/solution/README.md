# VS Code ဖွဲ့စည်းပုံ နမူနာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code တွင် Copilot အတွက် ဒေသတွင်းဆာဗာတစ်ခုကို စီစဉ်သတ်မှတ်ပြီး၊ ထို့နောက် ယခင်
တည်းဖြတ်သူက စီမံခန့်ခွဲသည့် ဖွဲ့စည်းပုံပုံစံနှင့် နှိုင်းယှဉ်ပါ။

## သင်ယူရမည့်အရာများ

stdio ဆာဗာတစ်ခု ထည့်ပြီး ကိရိယာခေါ်ဆိုမှု၏ ရလဒ်ကို စစ်ဆေးပါ။

## လိုအပ်ချက်များ

Copilot ပါဝင်သော VS Code နှင့် [TypeScript ပထမဆာဗာ](../../01-first-server/solution/typescript/README.md)
ကို အပြည့်အစုံသော repository clone တစ်ခုတွင် တည်ဆောက်ထားရန်။

## လက်ရှိ Copilot စနစ်ထည့်သွင်းမှု

တည်ဆောက်ပါ [TypeScript ပထမဆာဗာ](../../01-first-server/solution/typescript/README.md).
Copilot session တစ်ခုတွင် **MCP: Add Server**, ကို ရွေးပြီး **Command (stdio)**,
ကို ထည့်ပါ `node` ထို့နောက် တည်ဆောက်ထားသော `build/index.js`.
အမည်ပေးပြီး `hello-mcp` ကို ရွေးပါ **Global** > **Copilot Global**. Copilot ကို
၎င်း၏ `add` ကိရိယာကို အသုံးပြုခိုင်းပြီး ကိရိယာရလဒ်ကို စစ်ဆေးပါ။ အဆင့်အားလုံးအတွက် [သင်ခန်းစာ](../README.md)
ကို ကြည့်ပါ။

## ယခင်ဖွဲ့စည်းပုံ နမူနာ

အောက်ပါဖွဲ့စည်းပုံသည် အသုံးမပြုတော့သော
Local harness အတွက် တည်းဖြတ်သူက စီမံခန့်ခွဲသည့် ပုံစံဟောင်း နမူနာတစ်ခုဖြစ်သည်။ သတ်မှတ်ချက်နှင့် ကိုက်ညီသော entry များကို Copilot သို့ ပေးပို့နိုင်သော်လည်း
.NET နမူနာရှိ Local သီးသန့် input prompt ကိုမူ ပေးပို့၍မရပါ။ ပြန်လည်အသုံးမပြုမီ
[ဖွဲ့စည်းပုံဆိုင်ရာ အကိုးအကား](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ကို ကြည့်ပါ။

### ယခင်တည်းဖြတ်သူစီမံ mcp.json

ကိုးကားရန် အသုံးပြုနိုင်သော ဖိုင်တစ်ခုမှာ [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)ဖြစ်သည်။ ၎င်းကို `.vscode` VS Code တွင် ဖွင့်ထားသော workspace ရှိ ဖိုင်တွဲတစ်ခုသို့ ကူးယူပါ။

သင့်ဆာဗာကို ညွှန်ပြရန် လိုအပ်သလို ဆာဗာ entry ကို ပြောင်းပါ။ ၎င်းကို လုပ်ဆောင်ရန် command အပြည့်အစုံလည်း ထည့်ပါ။ absolute path ကို အသုံးပြုပါ၊ သို့မဟုတ် `${workspaceFolder}`: ကဲ့သို့သော relative path ကို အသုံးပြုပါ `build/index.js` သင်ဖွင့်ထားသော workspace သည် ဆာဗာ၏ ကိုယ်ပိုင်ဖိုင်တွဲဖြစ်မှသာ အလုပ်လုပ်သည်။

အထက်တွင် ရည်ညွှန်းထားသော နမူနာဖိုင်တွင် ဆာဗာ entry သည် အောက်ပါအတိုင်း ဖြစ်သည်။ ဤ repository ကို workspace အဖြစ် ဖွင့်ထားသည်ဟု ယူဆပြီး TypeScript ဆာဗာကို [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)မှ စတင်သည်။ ထို့ကြောင့် ထိုဆာဗာကို ဦးစွာ build လုပ်ပါ။

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

command မှ ရယူနိုင်သည့် GitHub repository root ကို ထည့်သွင်းရန် လိုအပ်နိုင်သည် `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js entry သည် `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`ကို လုပ်ဆောင်ခြင်းနှင့် ကိုက်ညီသည်။ .NET entry သည်လည်း `${workspaceFolder}` အစား `${input:repository-root}` ကို အသုံးပြုနိုင်သည်၊ repository ကို workspace အဖြစ် ဖွင့်ထားသည့်အခါတွင် ဖြစ်သည်။

- သင့်ဆာဗာဖိုင် တည်ရှိသည့်နေရာနှင့် ကိုက်ညီစေရန်၊ သို့မဟုတ် သင်ရွေးချယ်ထားသော runtime နှင့် ဆာဗာတည်နေရာအပေါ်မူတည်၍ ဆာဗာကို စတင်ရန် လိုအပ်သည့်အတိုင်း ဤဆာဗာ entry ကို ပြောင်းပါ။

## ယခင်ဆာဗာရှိ လုပ်ဆောင်ချက်များကို အသုံးပြုခြင်း

- ကို နှိပ်ပါ `play` ထည့်ပြီးသည်နှင့် *mcp.json* ကို *.vscode* ဖိုင်တွဲထဲသို့၊

    ရရှိနိုင်သည့် ကိရိယာအရေအတွက် တိုးလာကြောင်းပြသရန် ကိရိယာအိုင်ကွန် ပြောင်းလဲသွားသည်ကို သတိပြုပါ။ ကိရိယာအိုင်ကွန်သည် GitHub Copilot ရှိ chat ထည့်သည့်နေရာ၏ အပေါ်ဘက်တွင် ရှိသည်။

## ယခင်မျက်နှာပြင်တွင် ကိရိယာတစ်ခုကို လုပ်ဆောင်ခြင်း

- သင့်ကိရိယာ၏ ဖော်ပြချက်နှင့် ကိုက်ညီသော prompt တစ်ခုကို chat window တွင် ရိုက်ထည့်ပါ။ ဥပမာ၊ ကိရိယာကို စတင်အသုံးပြုရန် `add` "add 3 to 20" ကဲ့သို့ တစ်ခုခုကို ရိုက်ထည့်ပါ။

    ဤပုံတွင် ပြထားသကဲ့သို့ ကိရိယာကို လုပ်ဆောင်ရန် ရွေးချယ်နိုင်ကြောင်း ပြသသည့် ကိရိယာတစ်ခုသည် chat စာသားထည့်သည့်နေရာ၏ အပေါ်တွင် ပေါ်လာမည်။

    ![add ကိရိယာကို လုပ်ဆောင်ရန် ခွင့်ပြုချက်တောင်းထားသော ယခင် chat မျက်နှာပြင်။](../../../../../translated_images/my/vscode-agent.d5a0e0b897331060.webp)

    ကိရိယာကို ရွေးချယ်လိုက်ပါက အထက်တွင် ဖော်ပြခဲ့သည့်အတိုင်း သင့် prompt ဖြစ်ပါက "23" ဟူသော ကိန်းဂဏန်းရလဒ်ကို ရရှိမည်။

## ပြဿနာဖြေရှင်းခြင်း

Copilot က ဆာဗာကို စတင်၍မရပါက ဆာဗာကို build လုပ်ထားကြောင်းနှင့်
သတ်မှတ်ထားသော absolute path သည် `build/index.js`.

## သင်နားလည်မှုကို စစ်ဆေးပါ

က ဘာကို `${workspaceFolder}` ရည်ညွှန်းသနည်း။ ၎င်းသည် တည်းဖြတ်သူက စီမံခန့်ခွဲသည့် နမူနာရှိ
VS Code တွင် သင်ဖွင့်ထားသော ဖိုင်တွဲဖြစ်သည်။ ထို့ကြောင့် ဆာဗာလမ်းကြောင်းသည် ထို
ဖိုင်တွဲနှင့် နှိုင်းယှဉ်ထားရမည်။ Copilot ၏ မူရင်းဖွဲ့စည်းပုံမှာ မတူညီသော ပုံစံကို အသုံးပြုသည်။

## အနှစ်ချုပ်

လက်ရှိ Copilot စနစ်ထည့်သွင်းမှုနှင့် ယခင်တည်းဖြတ်သူစီမံ ဖွဲ့စည်းပုံတို့သည် ဆာဗာကို မှတ်ပုံတင်ရန် မတူညီသော
ပုံစံများကို အသုံးပြုသည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [stdio သယ်ယူပို့ဆောင်ရေး](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->