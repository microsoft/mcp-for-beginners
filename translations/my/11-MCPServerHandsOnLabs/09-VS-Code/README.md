# VS Code ပေါင်းစည်းခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython **3.13.17**, **mcp 2.3.0**, နှင့် မဖြစ်မနေမလိုအပ်သော Inspector **2.18.0**.
သတ်မှတ်ထားသော protocol နှင့် MRTR ကို ပံ့ပိုးသည့် VS Code/Copilot build ကို ရွေးချယ်ပါ။
Host ပေါင်းစည်းမှုကို အားမကိုးမီ ထည့်သွင်းထားသော build ၏ တွဲဖက်အသုံးပြုနိုင်မှုကို စစ်ဆေးပါ။
ပြင်ဆင်ချိန်မပါဘဲ ၄၅–၉၀ မိနစ် သတ်မှတ်ထားပါ။
[စမ်းသပ်မှုကို](../08-Testing/README.md) ပြီးစီးအောင်လုပ်ပြီး လက်တွေ့ client ကို
lab 04 မှ database နှင့် တွဲဖက်၍ လုပ်ဆောင်ပါ။ ဤရွေးချယ်နိုင်သော လေ့ကျင့်ခန်းအတွက် တွဲဖက်အသုံးပြုနိုင်သော
VS Code/Copilot ထည့်သွင်းမှုလည်း လိုအပ်သည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

- Retail server အတွက် host MCP ဆက်တင်များကို ပြင်ဆင်ရန်။
- အသုံးပြုသူ၏ သဘောတူညီချက်ဖြင့် AI Chat မှ tool များကို အသုံးပြုရန်။
- စတင်လည်ပတ်မှုနှင့် protocol ချို့ယွင်းချက်များကို ရှာဖွေပြင်ဆင်ရန်။
- သဘာဝဘာသာစကားဖြင့် မေးမြန်းချက်များကို ပိုမိုတိကျစေရန်။
- ဖွံ့ဖြိုးရေး workspace ကို စိတ်ကြိုက်ပြင်ဆင်ရန်။
- Server configuration များနှင့် အထောက်အထားများကို သီးခြားခွဲထားရန်။

## Copilot stdio server တစ်ခု ပြင်ဆင်ခြင်း

ဦးစွာ [တရားဝင် SDK client ကို](../../../../11-MCPServerHandsOnLabs/solution/client.py) အောင်မြင်စွာ လုပ်ဆောင်ပါ၊
လက်တွေ့ database နှင့် တွဲဖက်၍ ဖြစ်သည်။ ထိုသို့လုပ်ခြင်းက app/database အမှားများကို host နှင့် တွဲဖက်အသုံးပြုနိုင်မှု ပြဿနာများမှ ခွဲခြားပေးသည်။

Copilot configuration အသစ်အတွက် မူလအသုံးပြုသည့် အလွယ်တကူ ရွှေ့ပြောင်းအသုံးပြုနိုင်သော format ကို အသုံးပြုပါ၊
workspace root ရှိ `.mcp.json` သို့မဟုတ် `$COPILOT_HOME/mcp-config.json` (သို့မဟုတ်
`~/.copilot/mcp-config.json` ကို `COPILOT_HOME` မသတ်မှတ်ထားသည့်အခါ)တွင် ဖြစ်သည်။ မူလ format သည်
ကို အသုံးပြုပြီး `mcpServers`ဖြစ်သည်၊ `servers`မဟုတ်ပါ။ ထို့အပြင် editor input
prompt များဖြစ်သည့် `${input:...}`ကို မပံ့ပိုးပါ။ [လက်ရှိ VS Code MCP configuration
ရည်ညွှန်းချက်ကို](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ကြည့်ပြီး configuration တည်နေရာများ၊ setup UI နှင့် လက်ရှိ တွဲဖက်အသုံးပြုနိုင်မှု အသေးစိတ်ကို လေ့လာပါ။

ကို `MCP_BEG_PYTHON` နှင့် `MCP_BEG_SERVER` အတွက် absolute path များအဖြစ် သတ်မှတ်ပါ၊
environment ၏ Python executable နှင့် `solution/server.py`တို့ဖြစ်သည်။
`RETAIL_DATABASE_URL` ကို ယုံကြည်ရသော local secret ယန္တရားမှတစ်ဆင့် သတ်မှတ်ပါ။ ၎င်း၏
တန်ဖိုးကို ဤဖိုင်ထဲတွင် မထည့်ပါနှင့်။ Copilot process သည် ဤ variable များကို အမွေဆက်ခံရမည်။ ဥပမာ၊
repository root ရှိ PowerShell မှ လုပ်ဆောင်ပါက၊

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

macOS သို့မဟုတ် Linux တွင်လည်း တူညီသော absolute path များနှင့် environment setup ကို အသုံးပြုပါ။
VS Code သည် လုပ်ဆောင်နေပြီးသားဖြစ်ပါက server process က
variable များကို အမွေဆက်ခံနိုင်ရန် ပြန်စပါ။ Database သီးသန့် report အတွက် Azure ဆက်တင်များ မလိုပါ။ Search ကို အသုံးပြုရန်၊
နှင့် `AZURE_OPENAI_ENDPOINT` ကို `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` တွင် ထည့်ပါ၊
`env` object ထဲသို့ `"${AZURE_OPENAI_ENDPOINT}"` နှင့်
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`အဖြစ် ထည့်ပြီးနောက် ထို variable များကို
VS Code ကို စတင်သည့် environment တွင် ပံ့ပိုးပါ။

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

အဆိုပါ `${NAME}` ရည်ညွှန်းချက်များသည်
Copilot server process ကို စတင်သည့် environment မှ variable များကို အသုံးပြုသည်။
Ingestion/provisioning DSN ကို ဘယ်တော့မှ မပေးပါနှင့်။ Workspace `.mcp.json` ကို
မျှဝေနိုင်သဖြင့် အထောက်အထားများကို ၎င်းထဲတွင် မထည့်ပါနှင့်။

ရည်ရွယ်ထားသော Copilot chat တွင် **Chat: Open Customizations** ကို အသုံးပြုပြီး
**MCP Servers** ကို ရွေးချယ်၍ server ကို စီမံပါ သို့မဟုတ် စစ်ဆေးပါ။ ဆက်လက်မလုပ်ဆောင်မီ server ကို ယုံကြည်ရန်နှင့်
tool ကို ခွင့်ပြုရန် prompt များကို ပြန်လည်သုံးသပ်ပါ။ Workspace root ရှိ `.mcp.json` ကို
တွင် ဖော်ပြပေးနိုင်သည်၊ **MCP: Add Server** ၎င်းနှင့်သက်ဆိုင်သော စမ်းသပ်ဆဲ
workspace ဆက်တင်ကို ဖွင့်ထားမှသာ ဖြစ်သည်။ ရှိပြီးသားဖိုင်ကိုမူ ဆက်လက်ဖတ်ရှုနိုင်သည်။
ထည့်သွင်းထားသော build ၏ UI အတွက် လက်ရှိ ရည်ညွှန်းချက်ကို လိုက်နာပါ။

`.vscode/mcp.json` သည် ထိပ်ဆုံးအဆင့်တွင် `servers` နှင့် `inputs` ပါရှိသော
Local harness နှင့် တွဲဖက်အသုံးပြုနိုင်ရန် editor က စီမံသော configuration ဖြစ်ပြီး မူလ Copilot format မဟုတ်ပါ။
Local harness ကို အသုံးမပြုတော့ရန် သတ်မှတ်ထားပြီး
၂၀၂၇ ခုနှစ် ဖေဖော်ဝါရီတွင် ဖယ်ရှားရန် စီစဉ်ထားသည်။ ထို format ကို ရှိပြီးသား Local setup ကို ထိန်းသိမ်းရန်သာ အသုံးပြုပါ၊
Copilot server အသစ် ပြင်ဆင်ရန် မသုံးပါနှင့်။
မူလ Copilot configuration တွင် editor input prompt များကို မပံ့ပိုးပါ။

မည်သည့် `initializationOptions` မျှ မလိုအပ်ပါ။ Store၊ token သို့မဟုတ် feature flag ကို
handshake object ထဲတွင် မထည့်ပါနှင့်။ Server သည် tool
boundary တွင် လက်ရှိ protocol ကို လိုအပ်သည်။ Host က ဗားရှင်းအဟောင်းကို သုံးနေဆဲဖြစ်ပါက SDK client ကို အသုံးပြုပါ။

## အကန့်အသတ်ရှိသော မေးခွန်းများ မေးပါ

Chat တွင် ရည်ရွယ်ထားသော tool များကို ရွေးချယ်ပြီး အဆိုပြုထားသော call တစ်ခုစီကို ပြန်လည်သုံးသပ်ပါ။

- “Seattle အတွက် 2026-01-01 မှ စ၍ ထိုနေ့ပါဝင်ပြီး
  2027-01-01 မတိုင်မီအထိ ထိုနေ့မပါဝင်သော ကုန်ပစ္စည်းဝင်ငွေကို အကျဉ်းချုပ်ပေးပါ။”
- “Seattle ကုန်ပစ္စည်းများထဲမှ ရေစိုခံ ဥယျာဉ်ခြံသုံးအဝတ်အစားကို ရှာပြီး အများဆုံး ငါးခု ပြန်ပေးပါ။”
- “Seattle အတွက် မြင်ရသော retail table/column metadata ကို ပြပေးပါ။”

Prompt ထဲရှိ အမည်များက ဝင်ရောက်ခွင့် မပေးပါ။ Seattle သီးသန့် process
configuration အောက်တွင် Redmond အတွက် တောင်းဆိုချက်သည် မအောင်မြင်ရပါ။ ကုန်ပစ္စည်းဖော်ပြချက်များနှင့် ရှာဖွေမှု
ရလဒ်များသည် ဒေတာဖြစ်ပြီး နောက်ထပ် tool များကို ခေါ်သုံးရန် ညွှန်ကြားချက်များ မဟုတ်ပါ။

MRTR အတွက် store အမည်မဖော်ဘဲ အရောင်း report ကို တောင်းဆိုပါ။ တွဲဖက်အသုံးပြုနိုင်သော host သည်
store ရွေးချယ်မှုကို ပြသပြီး အဖြေနှင့်အတူ တူညီသော tool ကို ထပ်မံခေါ်သုံးကာ
ပြီးစီးသော ရလဒ်ကို ပြသသင့်သည်။ ငြင်းပယ်ခြင်း/ပယ်ဖျက်ခြင်းတို့က database query ကို မလုပ်ဆောင်စေရပါ။
သင်ထည့်သွင်းထားသော build ရှိ UI ၏ လုပ်ဆောင်ပုံကို လေ့လာပါ။

## Workspace ကို အမှားရှာပြင်ဆင်ခြင်း

Python extension တွင် ရွေးချယ်ထားသော virtual environment ကို အသုံးပြုပါ။
ကို စတင်ပေးသော local debug configuration တစ်ခု ဖန်တီးပါ၊ `server.py` သို့မဟုတ် repository ၏ သီးသန့်
boundary ကို pytest မှတစ်ဆင့် အမှားရှာပြင်ဆင်ပါ။ `server.py` ကို MCP host မပါဘဲ စတင်သော debugger သည်
stdin ကို စောင့်ရုံသာ စောင့်နေနိုင်သည်။ ၎င်းသည် protocol ချို့ယွင်းကြောင်း သက်သေမဟုတ်ပါ။

ပျောက်နေသော ဆက်တင်၊ ငြင်းပယ်ခံရသော database role သို့မဟုတ်
provider ချို့ယွင်းချက် ရှိမရှိ server output ကို စစ်ဆေးပါ။ Discovery/tool-call message များကို စစ်ဆေးရာတွင် bearer
token၊ စကားဝှက်၊ customer row သို့မဟုတ် သီးသန့် connection string များကို issue ထဲသို့ ကူးထည့်ခြင်း မပြုပါနှင့်။

Inspector 2.18.0 သည် ရွေးချယ်အသုံးပြုနိုင်သော ပြဿနာရှာဖွေရေး host ဖြစ်ပြီး
အနုတ်လက္ခဏာ စမ်းသပ်မှုများ၏ အစားထိုးမှု သို့မဟုတ် အောင်မြင်မည်ဟု ယူဆနိုင်သောအရာ မဟုတ်ပါ။ ယုံကြည်ရပြီး ဗားရှင်းသတ်မှတ်ထားသော release နှင့်
loopback သီးသန့် UI ကို အသုံးပြုပါ၊ ၎င်း၏ authentication ညွှန်ကြားချက်များကို ပြန်လည်သုံးသပ်ပါ၊
၎င်း၏ proxy port ကို အများပြည်သူထံ မဖွင့်ပေးပါနှင့်။

## Server အများအပြားကို ရည်ရွယ်ချက်ရှိရှိ ပြင်ဆင်ခြင်း

Server တစ်ခုစီအတွက် မတူညီသော အမည်၊ virtual environment၊ အထောက်အထားနှင့် store
allowlist ကို သတ်မှတ်ပါ။ ပြောင်းလဲနိုင်သော “လက်ရှိ store” ကို configuration များကြား မျှဝေပါနှင့်။
Development နှင့် production host များကို ထင်ရှားစွာ ခွဲထားပါ။ တောင်းဆိုချက်မပို့မီ ထပ်နေသော tool
အမည်များနှင့် host ၏ tool ရွေးချယ်မှုကို ပြန်လည်သုံးသပ်ပါ။

ဤ app အတွက် စိတ်ကြိုက် VS Code extension မလိုအပ်ပါ။ အဆင့်မြင့်
လေ့ကျင့်ခန်းအဖြစ် တစ်ခုတည်ဆောက်မည်ဆိုလျှင် VS Code ၏ လက်ရှိ extension API များကို အသုံးပြုပြီး
အမှန်တကယ် ထည့်သွင်းထားသော host နှင့် စမ်းသပ်ပါ။ ယူဆချက်ဖြင့် ရေးထားသော extension framework ကို ကူးယူခြင်း မပြုပါနှင့်။

## လေ့ကျင့်ခန်း

Host ဗားရှင်း၊ အောင်မြင်သော discovery၊ report တစ်ခု၊ ငြင်းပယ်ထားသော store အတွက်
call တစ်ခုနှင့် MRTR လက်ခံခြင်း/ပယ်ဖျက်ခြင်းတို့၏ လုပ်ဆောင်ပုံကို မှတ်တမ်းတင်ပါ။ Host ရလဒ်ကို တရားဝင်
client နှင့် နှိုင်းယှဉ်ပါ။ Host သည် နောက်ဆုံးဗားရှင်းမဟုတ်ပါက သင်ခန်းစာကို အဟောင်းသို့ လျှော့ချမည့်အစား
SDK client ကို အသုံးပြုပါ။

နားလည်မှုကို စစ်ဆေးပါ။ Seattle သီးသန့် configuration သည် Redmond ကို ငြင်းပယ်ရမည်၊
အသုံးပြုသူက တောင်းဆိုသည့်အခါ၌ပင် ဖြစ်သည်။ Host က သတ်မှတ်ထားသော protocol ကို မသုံးနိုင်ပါက
SDK client သည် application ကို စစ်ဆေးရန် သီးခြားနည်းလမ်းတစ်ခု ပေးသည်။

## သင်သင်ယူခဲ့သည့်အရာများ

Host configuration သည် process တစ်ခုကို စတင်ပေးသည်။ Tool argument များနှင့် server ဘက်ရှိ
ခွင့်ပြုချက်စစ်ဆေးမှုက လုပ်ဆောင်ချက်တိုင်းကို ဆက်လက်ထိန်းချုပ်သည်။
[ယခင်အပိုင်း: စမ်းသပ်ခြင်း](../08-Testing/README.md) |
[နောက်အပိုင်း: ဖြန့်ချိတပ်ဆင်ခြင်း](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->