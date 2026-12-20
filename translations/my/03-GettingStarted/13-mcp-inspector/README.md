# MCP Inspector ဖြင့် အမှားရှာဖွေခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူ။ **ခန့်မှန်းကြာချိန်:** စတင်ပြင်ဆင်ချိန်မပါဘဲ ၃၀–၄၅ မိနစ်။
**လိုအပ်ချက်:** [သင်၏ ပထမဆုံး server](../01-first-server/README.md) နှင့်
[Streamable HTTP](../06-http-streaming/README.md).

**သင်ယူမှုအစီအစဉ်:** [ယခင်သင်ခန်းစာ- Streamable HTTP](../06-http-streaming/README.md) |
[နောက်သင်ခန်းစာ- MCP လုံခြုံရေး](../../02-Security/README.md).

> [!NOTE]
> ဤလမ်းညွှန်ပါ ကွန်ရက်နမူနာများတွင် **Streamable HTTP** သယ်ယူပို့ဆောင်ရေးနည်းလမ်း
> (`--transport http`) နှင့် server ၏ `/mcp` အဆုံးမှတ်ကို အသုံးပြုထားသည်။ ယခင် HTTP+SSE
> သယ်ယူပို့ဆောင်ရေးနည်းလမ်း (`/sse` အဆုံးမှတ်ကို) MCP သတ်မှတ်ချက်တွင် အသုံးမပြုရန် သတ်မှတ်ခဲ့သည် `2025-03-26`; အသုံးပြုပါ
> `--transport sse` အဆင့်မြှင့်တင်ခြင်း မပြုရသေးသော ရှေးဟောင်း server များကို စမ်းသပ်ရန်အတွက်သာ။

ဤ **MCP Inspector** သည် AI host အက်ပ်အပြည့်အစုံ မလိုအပ်ဘဲ သင့် MCP server များကို အပြန်အလှန် စမ်းသပ်ပြီး ပြဿနာရှာဖွေနိုင်စေသည့် မရှိမဖြစ် အမှားရှာဖွေရေးကိရိယာဖြစ်သည်။ ၎င်းကို “MCP အတွက် Postman” ဟု မှတ်ယူနိုင်သည်။ ၎င်းတွင် တောင်းဆိုမှုများ ပေးပို့ရန်၊ တုံ့ပြန်မှုများ ကြည့်ရန်နှင့် သင့် server ၏ လုပ်ဆောင်ပုံကို နားလည်ရန် ရုပ်ပုံအခြေပြု မျက်နှာပြင် ပါဝင်သည်။

## သင်လေ့လာရမည့်အရာများ

Inspector ကို server တစ်ခုနှင့် ချိတ်ဆက်ခြင်း၊ ၎င်း၏ tool များနှင့် တုံ့ပြန်မှုများကို စစ်ဆေးခြင်း၊ အမှား
အသေးစိတ်အချက်အလက်များကို အသုံးပြု၍ တောင်းဆိုမှုတစ်ခုကို ပြဿနာရှာဖွေခြင်း။

## MCP Inspector ကို အဘယ်ကြောင့် အသုံးပြုသနည်း။

MCP server များ တည်ဆောက်ရာတွင် အောက်ပါစိန်ခေါ်မှုများကို မကြာခဏ ကြုံတွေ့ရနိုင်သည်-

- **"ကျွန်ုပ်၏ server အမှန်တကယ် အလုပ်လုပ်နေပါသလား?"** - Inspector က ချိတ်ဆက်မှုအခြေအနေကို ပြသသည်
- **"ကျွန်ုပ်၏ tool များကို မှန်ကန်စွာ မှတ်ပုံတင်ထားပါသလား?"** - Inspector က ရရှိနိုင်သော tool အားလုံးကို စာရင်းပြုစုသည်
- **"တုံ့ပြန်မှုပုံစံက ဘယ်လိုလဲ?"** - Inspector က JSON တုံ့ပြန်မှုအပြည့်အစုံကို ပြသသည်
- **"ဤ tool က ဘာကြောင့် အလုပ်မလုပ်တာလဲ?"** - Inspector က အမှားမက်ဆေ့ချ်အသေးစိတ်ကို ပြသသည်

## လိုအပ်ချက်များ

- Node.js 26.14.0 LTS (command line စစ်ဆေးမှုများအတွက် အသုံးပြုသည်)
- npm (Node.js နှင့်အတူ ပါဝင်သည်)
- စမ်းသပ်ရန် MCP server တစ်ခု (ကြည့်ပါ [Module 3.1 - ပထမဆုံး Server](../01-first-server/README.md))

## တပ်ဆင်ခြင်း

Inspector 2.17.0 သည် [အထက်ပိုင်း လုံခြုံရေးသတိပေးချက်](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
ကြောင့် ထိခိုက်နိုင်သည်။ ထိုအစား ပြင်ဆင်ထားသော 2.18.0 ထုတ်ဝေမှုကို အသုံးပြုပါ။

ဤ command များကို အသုံးပြုရန် npm registry မှ Inspector 2.18.0 ကို ရရှိနိုင်ရမည်။
registry တွင် ထိုဗားရှင်းကို ရှာမတွေ့ပါက
[source-build ညွှန်ကြားချက်များ](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ကို အသုံးပြုပြီး CLI သာအသုံးပြုနိုင်သည့် အစားထိုးနည်းလမ်းကို ရယူပါ။ ဗားရှင်းဟောင်းကို အစားထိုးမသုံးပါနှင့်။

### ရွေးချယ်မှု ၁- npx ဖြင့် လုပ်ဆောင်ခြင်း (အမြန်စမ်းသပ်ရန် အကြံပြုသည်)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### ရွေးချယ်မှု ၂- တစ်ကမ္ဘာလုံးအတွက် ထည့်သွင်းခြင်း

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### ရွေးချယ်မှု ၃- သင့်ပရောဂျက်တွင် ထည့်ခြင်း

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

ထည့်ပါ `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## သင့် Server သို့ ချိတ်ဆက်ခြင်း

ပရိုတိုကောခေတ်ကို ရွေးပါ **ခေတ်သစ်** ကို UI တွင် ရွေးပါ။ CLI command များတွင်
`--protocol-era modern`ကို ထည့်သွင်းရမည်။ ယာယီ target အတွက် မူလတန်ဖိုးမှာ legacy ဖြစ်နိုင်သည်။
အထက်ပါ source-build အစားထိုးနည်းလမ်းသည် CLI အတွက်သာဖြစ်ပြီး web UI အတွက် မဟုတ်ပါ။

ပြည့်စုံသော ဒေသတွင်းနမူနာတစ်ခုအတွက်
[TypeScript ပထမဆုံး server လမ်းညွှန်](../01-first-server/solution/typescript/README.md):
ကို လိုက်နာ၍ ၎င်းကို ထည့်သွင်းတည်ဆောက်ပါ၊ ထို့နောက် Inspector CLI command ကို အသုံးပြုပြီး `add`
tool ကို စာရင်းပြုစုပါ။ အောက်ပါ command များတွင် နမူနာ server လမ်းကြောင်းများကို အသုံးပြုထားသည်။ ၎င်းတို့ကို သင့်ကိုယ်ပိုင် server အတွက်
လမ်းကြောင်းများဖြင့် အစားထိုးပါ။

### stdio Server များ (ဒေသတွင်း လုပ်ငန်းစဉ်)

စံထည့်သွင်းမှုမှတစ်ဆင့် ဆက်သွယ်သော server များအတွက်/အထွက်-

Inspector သည် server ကို အနည်းဆုံးပတ်ဝန်းကျင်ဖြင့် စတင်သောကြောင့် shell variable များကို
အလိုအလျောက် လက်ဆင့်ကမ်းပေးမည်မဟုတ်ပါ။ `-e` အထိခိုက်မခံသော တန်ဖိုးများမဟုတ်မှသာ အသုံးပြုပါ။
အထောက်အထားအချက်အလက်များ လိုအပ်သည့် server များအတွက်
သင့်ပတ်ဝန်းကျင်နှင့် သင့်လျော်သော လုံခြုံသည့် အထောက်အထားအချက်အလက် စီမံခန့်ခွဲမှုနည်းလမ်းကို အသုံးပြုပြီး လျှို့ဝှက်ချက်များကို argument များထဲ မထည့်ပါနှင့်။

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

command argument များကို process စာရင်းများနှင့် shell မှတ်တမ်းများတွင် မြင်တွေ့နိုင်သည်။ အမှန်တကယ်
အထောက်အထားအချက်အလက်များကို command line ပေါ်တွင် မထည့်ပါနှင့်။

### Streamable HTTP Server များ (ကွန်ရက်)

HTTP ဝန်ဆောင်မှုအဖြစ် လုပ်ဆောင်နေသော server များအတွက်-

1. သင့် server ကို ဦးစွာ စတင်ပါ-
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector ကို စတင်ပြီး ချိတ်ဆက်ပါ-
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector မျက်နှာပြင် အကျဉ်းချုပ်

အောက်ပါ သဘောတရားပြပုံတွင် Inspector session တစ်ခုကို ဖော်ပြထားသည်။ ၎င်းသည် လက်ရှိ UI ၏
တိကျသော မျက်နှာပြင်ပုံ မဟုတ်ပါ-

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Tool များကို စမ်းသပ်ခြင်း

### ရရှိနိုင်သော Tool များကို စာရင်းပြုစုခြင်း

ထည့်သွင်းမှု schema တစ်ခုက tool တစ်ခု လက်ခံနိုင်သော ပါရာမီတာများကို ဖော်ပြသည်။

1. ကို နှိပ်ပါ **Tools** တဘ်
2. Inspector က အလိုအလျောက် ခေါ်ယူသည် `tools/list`
3. မှတ်ပုံတင်ထားသော tool အားလုံးနှင့်အတူ အောက်ပါတို့ကို တွေ့ရမည်-
   - Tool အမည်
   - ဖော်ပြချက်
   - ထည့်သွင်းမှု schema (ပါရာမီတာများ)

### Tool တစ်ခုကို ခေါ်ယူခြင်း

1. စာရင်းထဲမှ tool တစ်ခုကို ရွေးပါ
2. ဖောင်တွင် လိုအပ်သော ပါရာမီတာများကို ဖြည့်ပါ
3. ကို နှိပ်ပါ **Run Tool**
4. ရလဒ်ဘောင်တွင် တုံ့ပြန်မှုကို ကြည့်ပါ

**ဥပမာ- ဂဏန်းတွက်စက် tool ကို စမ်းသပ်ခြင်း**

ဤသည်မှာ သရုပ်ပြရလဒ်ဖြစ်ပြီး စာသားအတိအကျမှာ server ပေါ် မူတည်သည်။

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Tool အမှားများကို အမှားရှာဖွေခြင်း

tool တစ်ခု အလုပ်မလုပ်သည့်အခါ Inspector က အောက်ပါတို့ကို ပြသသည်-

အောက်ပါတို့သည် သရုပ်ပြထားသော ပရိုတိုကောအမှားဖြစ်သည်။ အချို့ tool ချို့ယွင်းမှုများတွင်
အစား tool ရလဒ်တစ်ခုကို ပြန်ပေးသည် `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

အဖြစ်များသော အမှားကုဒ်များ-
| ကုဒ် | အဓိပ္ပာယ် |
|------|---------|
| -32700 | ခွဲခြမ်းစိတ်ဖြာမှု အမှား (မမှန်ကန်သော JSON) |
| -32600 | မမှန်ကန်သော တောင်းဆိုမှု |
| -32601 | နည်းလမ်းကို ရှာမတွေ့ပါ |
| -32602 | မမှန်ကန်သော ပါရာမီတာများ |
| -32603 | အတွင်းပိုင်း အမှား |

---

## အရင်းအမြစ်များကို စမ်းသပ်ခြင်း

### အရင်းအမြစ်များကို စာရင်းပြုစုခြင်း

URI တစ်ခုသည် အရင်းအမြစ်တစ်ခုကို သတ်မှတ်ပေးသည်။ ၎င်း၏ MIME အမျိုးအစားက အကြောင်းအရာအမျိုးအစားကို ဖော်ပြသည်။ ၎င်းက
ကဲ့သို့သော အရာများကို ပြန်ပေးသည် `application/json`.

1. ကို နှိပ်ပါ **Resources** တဘ်
2. Inspector က ခေါ်ယူသည် `resources/list`
3. အောက်ပါတို့ကို တွေ့ရမည်-
   - အရင်းအမြစ် URI များ
   - အမည်များနှင့် ဖော်ပြချက်များ
   - MIME အမျိုးအစားများ

### အရင်းအမြစ်တစ်ခုကို ဖတ်ခြင်း

1. အရင်းအမြစ်တစ်ခုကို ရွေးပါ
2. ကို နှိပ်ပါ **Read Resource**
3. ပြန်ပေးသည့် အကြောင်းအရာကို ကြည့်ပါ

**သရုပ်ပြရလဒ်:** သင့် server ၏ အရင်းအမြစ်နှင့် အကြောင်းအရာသည် ကွဲပြားမည်ဖြစ်သည်။

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Prompt များကို စမ်းသပ်ခြင်း

### Prompt များကို စာရင်းပြုစုခြင်း

1. ကို နှိပ်ပါ **Prompts** တဘ်
2. Inspector က ခေါ်ယူသည် `prompts/list`
3. ရရှိနိုင်သော prompt ပုံစံများကို ကြည့်ပါ

### Prompt တစ်ခုကို ရယူခြင်း

1. Prompt တစ်ခုကို ရွေးပါ
2. လိုအပ်သော argument များရှိပါက ဖြည့်ပါ
3. ကို နှိပ်ပါ **Get Prompt**
4. ဖော်ပြပြီးသား prompt မက်ဆေ့ချ်များကို ကြည့်ပါ

---

## မက်ဆေ့ချ်မှတ်တမ်းကို ခွဲခြမ်းစိတ်ဖြာခြင်း

မက်ဆေ့ချ်မှတ်တမ်းတွင် MCP ပရိုတိုကော မက်ဆေ့ချ်များကို ပြသသည်။ `2026-07-28` တွင် မပါဝင်ပါ
`initialize` handshake ဖြစ်ပြီး တောင်းဆိုမှုတစ်ခုကို အရင်ပေးပို့ရန် မလိုပါ။ Server တိုင်းသည် မဖြစ်မနေ
ကို အကောင်အထည်ဖော်ရမည် `server/discover`; client တစ်ခုက ၎င်းကို ခေါ်နိုင်သည်၊ သို့မဟုတ် သာမန်
တောင်းဆိုမှုကို အရင်ပေးပို့နိုင်သည်။ အကြောင်းမှာ တောင်းဆိုမှုတိုင်းတွင် ၎င်း၏ ကိုယ်ပိုင်ဗားရှင်းနှင့် စွမ်းဆောင်ရည်များ ပါဝင်သောကြောင့်ဖြစ်သည်
တွင် `_meta`.

အောက်ပါ transcript နှစ်ခုသည် **မှန်ကန်သော အစီအစဉ်နှစ်မျိုး၏ နမူနာများဖြစ်ပြီး**, စည်းမျဉ်းတစ်ခု မဟုတ်ပါ
Inspector သို့မဟုတ် အခြား client တစ်ခုခုက လိုက်နာရမည့်။ ဖတ်ရလွယ်စေရန် မဖြစ်မနေလိုအပ်သော
တောင်းဆိုမှု metadata နှင့် အကြောင်းအရာကို ချန်လှပ်ထားသော အတိုကောက်ပုံစံများဖြစ်သည်။ မူရင်း HTTP
[လက်စွဲ နမူနာ](../08-testing/README.md#manual-testing) ကို အသုံးပြုပြီး raw တောင်းဆိုမှုများကို ကြည့်ပါ။

**ဥပမာ A- ဤ client သည် အချက်အလက်များကို အရင်ရှာဖွေသည်.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**ဥပမာ B- ဤ client သည် ရှာဖွေမှုကို ကျော်သွားသည်.** `tools/list` သည် ပထမဆုံး ခေတ်သစ်
တောင်းဆိုမှုဖြစ်ပြီး အောင်မြင်သည်-

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

အဆိုပါ `first-request-without-discovery` အဆင့်ကို မျှဝေထားသော
[3.17 wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) က စစ်ဆေးသည်
ဥပမာ B ကို အမှန်တကယ် server တစ်ခုဖြင့် စမ်းသပ်ပါ။ ၎င်းကို
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### သတိပြုရမည့်အချက်များ

- **တောင်းဆိုမှု/တုံ့ပြန်မှု အတွဲများ**: တစ်ခုစီတိုင်းတွင် ကိုက်ညီသည့် `→` တစ်ခု ရှိသင့်သည် `←`
- **အမှားမက်ဆေ့ချ်များ**: ကို ရှာကြည့်ပါ `"error"` တုံ့ပြန်မှုများထဲတွင်
- **အချိန်ကိုက်မှု**: အချိန်ကွာဟမှုကြီးမားပါက စွမ်းဆောင်ရည်ပြဿနာများ ရှိနိုင်သည်
- **ပရိုတိုကောဗားရှင်း**: တောင်းဆိုမှုတစ်ခုစီ၏ `_meta` သည် server ၏ `supportedVersions`ထဲမှ ဗားရှင်းတစ်ခုကို ကြေညာသည်။ မပံ့ပိုးသော ဗားရှင်းကို အသုံးပြုပါက အမှားပြန်ပေးသည် `-32022`

---

## VS Code ပေါင်းစည်းအသုံးပြုခြင်း

Inspector ကို VS Code မှ တိုက်ရိုက် လုပ်ဆောင်နိုင်သည်-

### launch.json ကို အသုံးပြုခြင်း

တည်ဆောက်ပြီးသား [TypeScript ပထမဆုံး server နမူနာ](../01-first-server/solution/typescript/README.md)
ကို VS Code workspace အဖြစ် ဖွင့်ပါ။ အောက်ပါ configuration များသည် ၎င်း၏
`build/index.js`ကို အသုံးပြုသည်။ နမူနာကို အရင်တည်ဆောက်ပါ။

ပထမဦးစွာ ကျပန်းတန်ဖိုးအသစ်တစ်ခု `MCP_INSPECTOR_API_TOKEN` ကို ပတ်ဝန်းကျင်တွင် ထုတ်လုပ်ပါ
VS Code ကို စတင်ရန် အသုံးပြုမည့်။ ဥပမာ၊ Node.js ရရှိနိုင်သော shell တစ်ခုတွင်-

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

ထိုပတ်ဝန်းကျင်မှ VS Code ကို စတင်ပါ၊ သို့မှသာ ၎င်း၏ task များနှင့် launch configuration တို့သည်
တူညီသောတန်ဖိုးကို ဆက်ခံရရှိမည်ဖြစ်သည်။ token ကို မျှဝေမပေးပါနှင့်။

ထည့်ပါ `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Task များကို အသုံးပြုခြင်း

ထည့်ပါ `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

task နှင့် browser တို့သည် ပတ်ဝန်းကျင်မှ ရရှိသော token တစ်ခုတည်းကို အသုံးပြုသည်။ task က
Inspector ၏ ကိုယ်ပိုင် browser ဝင်းဒိုးကို ပိတ်ထားသည်။ ၎င်း၏ `endsPattern` သည် web ဝန်ဆောင်မှု၏ ready မက်ဆေ့ချ်ကို စောင့်သည်။
token နှင့် ဒေသတွင်း URL ကို လျှို့ဝှက်ထားပါ။

---

## အဖြစ်များသော အမှားရှာဖွေရေး အခြေအနေများ

### အခြေအနေ ၁- Server ချိတ်ဆက်၍ မရခြင်း

**လက္ခဏာများ:** Inspector တွင် “ချိတ်ဆက်မှုပြတ်တောက်သွားသည်” ဟုပြခြင်း သို့မဟုတ် “ချိတ်ဆက်နေသည်...” အခြေအနေတွင် ရပ်နေခြင်း

**စစ်ဆေးရန်စာရင်း:**
1. ✅ Server command မှန်ကန်ပါသလား။
2. ✅ လိုအပ်သော dependency အားလုံးကို ထည့်သွင်းထားပါသလား။
3. ✅ Server လမ်းကြောင်းသည် absolute ဖြစ်ပါသလား၊ သို့မဟုတ် လက်ရှိဖိုင်တွဲကို အခြေခံထားပါသလား။
4. ✅ လိုအပ်သော ပတ်ဝန်းကျင် variable များကို သတ်မှတ်ထားပါသလား။

**အမှားရှာဖွေရေး အဆင့်များ:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### အခြေအနေ ၂- Tool များ ပေါ်မလာခြင်း

**လက္ခဏာများ:** Tools တဘ်တွင် စာရင်းအလွတ်ပေါ်နေခြင်း

**ဖြစ်နိုင်သော အကြောင်းရင်းများ:**
1. Server စတင်ချိန်တွင် tool များကို မှတ်ပုံတင်ထားခြင်း မရှိခြင်း
2. စတင်ပြီးနောက် server ရပ်တန့်သွားခြင်း
3. `tools/list` handler က array အလွတ်တစ်ခုကို ပြန်ပေးနေခြင်း

**အမှားရှာဖွေရေး အဆင့်များ:**
1. မက်ဆေ့ချ်မှတ်တမ်းတွင် `tools/list` တုံ့ပြန်မှုကို စစ်ဆေးပါ
2. သင့် tool မှတ်ပုံတင်သည့် ကုဒ်တွင် မှတ်တမ်းရေးခြင်း ထည့်ပါ
3. စစ်ဆေးပါ `@mcp.tool()` decorator များ ရှိနေကြောင်း (Python)

### အခြေအနေ ၃- Tool က အမှားပြန်ပေးခြင်း

**လက္ခဏာများ:** Tool ခေါ်ဆိုမှုက အမှားတုံ့ပြန်မှုကို ပြန်ပေးခြင်း

**အမှားရှာဖွေရေး နည်းလမ်း:**
1. အမှားမက်ဆေ့ချ်ကို သေချာဖတ်ပါ
2. ပါရာမီတာအမျိုးအစားများသည် schema နှင့် ကိုက်ညီမှုရှိမရှိ စစ်ဆေးပါ
3. try/catch ကို အသေးစိတ်အမှားမက်ဆေ့ချ်များဖြင့် ထည့်ပါ
4. stack trace များအတွက် server မှတ်တမ်းများကို စစ်ဆေးပါ

**တိုးတက်ကောင်းမွန်သော အမှားကိုင်တွယ်မှု ဥပမာ:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### အခြေအနေ ၄- အရင်းအမြစ်အကြောင်းအရာ မရှိခြင်း

**လက္ခဏာများ:** အရင်းအမြစ်ကို ပြန်ပေးသော်လည်း အကြောင်းအရာမှာ အလွတ် သို့မဟုတ် null ဖြစ်နေခြင်း

**စစ်ဆေးရန်စာရင်း:**
1. ✅ ဖိုင်လမ်းကြောင်း သို့မဟုတ် URI မှန်ကန်သည်
2. ✅ Server တွင် အရင်းအမြစ်ကို ဖတ်ရှုခွင့်ရှိသည်
3. ✅ အရင်းအမြစ်အကြောင်းအရာကို မှန်ကန်စွာ ပြန်ပေးနေသည်

---

## Inspector ၏ အဆင့်မြင့် လုပ်ဆောင်ချက်များ

### စိတ်ကြိုက် Header များ (HTTP နှင့် SSE)

ဤ command များတွင် နမူနာ token တစ်ခုကို အသုံးပြုထားသည်။ အမှန်တကယ် အထောက်အထားအချက်အလက်များကို
အခြား process များ သို့မဟုတ် shell မှတ်တမ်းများတွင် ပေါ်ထွက်နိုင်သည့် command line ထဲသို့ မထည့်ပါနှင့်။

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector အမှားများအတွက် Stack Trace များ

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (သို့မဟုတ် `DEBUG`) ဖြင့် Inspector အမှားဖြစ်သည့်အခါ stack trace အပြည့်အစုံကို ပြသစေသည်။ သင့် server လုပ်ဆောင်ပုံကို ကြည့်ရန် stderr အထွက်ကို ကြည့်ပါ။ Inspector က ၎င်းကို web UI တွင် ပြသပေးပြီး history ဘောင်ရှိ မက်ဆေ့ချ်များကိုလည်း ကြည့်နိုင်သည်။

### Session များကို မှတ်တမ်းတင်ခြင်း

နောက်ပိုင်း ခွဲခြမ်းစိတ်ဖြာရန်အတွက် Inspector က မက်ဆေ့ချ်မှတ်တမ်းများကို ထုတ်ယူပေးနိုင်သည်-
1. ကို နှိပ်ပါ **Export Log** မက်ဆေ့ချ်ဘောင်တွင်
2. JSON ဖိုင်ကို သိမ်းဆည်းပါ
3. မမျှဝေမီ အထောက်အထားအချက်အလက်များ၊ token များ၊ ကိုယ်ရေးကိုယ်တာဒေတာနှင့် အခြား
   ထိခိုက်လွယ်သော အချက်အလက်များကို မှတ်တမ်းမှ ဖယ်ရှားပါ။

---

## အကောင်းဆုံး လုပ်ဆောင်နည်းများ

1. **အစောပိုင်းကတည်းက မကြာခဏ စမ်းသပ်ပါ** - အမှားဖြစ်မှသာ မဟုတ်ဘဲ ဖွံ့ဖြိုးရေးလုပ်နေစဉ် Inspector ကို အသုံးပြုပါ
2. **ရိုးရှင်းစွာ စတင်ပါ** - ရှုပ်ထွေးသော tool ခေါ်ဆိုမှုများမတိုင်မီ အခြေခံချိတ်ဆက်မှုကို စမ်းသပ်ပါ
3. **Schema ကို စစ်ဆေးပါ** - အမှားအများစုသည် ပါရာမီတာအမျိုးအစား မကိုက်ညီမှုများကြောင့် ဖြစ်သည်
4. **အမှားမက်ဆေ့ချ်များကို ဖတ်ပါ** - MCP အမှားများသည် ပုံမှန်အားဖြင့် ရှင်းလင်းစွာ ဖော်ပြထားသည်
5. **Inspector ကို ဖွင့်ထားပါ** - ဖွံ့ဖြိုးရေးလုပ်နေစဉ် ပြဿနာများကို အချိန်မီ ဖမ်းမိစေသည်

---

## အကျဉ်းချုပ်

Inspector သည် server ၏ လုပ်ဆောင်ချက်များကို ရှာဖွေပြီး ခေါ်ယူရန်နှင့်
တုံ့ပြန်မှုများကို စုံစမ်းရန် ကူညီပေးသည်။ ဤသင်ခန်းစာရှိ နမူနာများအတွက် ခေတ်သစ်ပရိုတိုကောမုဒ်ကို အသုံးပြုပါ။

## သင်နားလည်မှုကို စစ်ဆေးပါ

1. tool များကို စာရင်းပြုစုသည့်အခါ Inspector က ဘာကို ပြသသနည်း။
2. ဒေသတွင်း tool ခေါ်ဆိုမှု အောင်မြင်ခြင်းက အဝေးရှိ deployment တစ်ခု လုံခြုံကြောင်း သက်သေပြပါသလား။

tool စာရင်းတွင် server ၏ ရရှိနိုင်သော tool များကို ဖော်ပြထားသည်။ အောင်မြင်သော ခေါ်ဆိုမှုသည်
လုပ်ဆောင်ပုံကို စစ်ဆေးရန် အထောက်အကူပြုသော်လည်း အဝေးရှိ deployment ၏ လုံခြုံရေးကို အတည်မပြုနိုင်ပါ။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [MCP လုံခြုံရေး](../../02-Security/README.md)။ ထို့နောက်
[ရိုးရှင်းသော အထောက်အထားစစ်ဆေးမှု](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)နှင့်
[Microsoft Entra လုံခြုံရေး](../../05-AdvancedTopics/mcp-security-entra/README.md).
တို့ကို လေ့လာပါ။ ထို့နောက် [စမ်းသပ်ခြင်း](../08-testing/README.md) နှင့်
[deployment](../09-deployment/README.md).

---

## ထပ်ဆောင်း အရင်းအမြစ်များ

- [MCP Inspector GitHub Repository](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - ပရိုတိုကော မက်ဆေ့ချ်များ](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->