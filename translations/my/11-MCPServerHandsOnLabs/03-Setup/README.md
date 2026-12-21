# ပတ်ဝန်းကျင် ပြင်ဆင်ခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython **3.13.17**, **mcp 2.3.0**, နှင့် ရွေးချယ်နိုင်သော Inspector ကို အသုံးပြုသည် **2.18.0**.
အဆိုပါ [ဖြေရှင်းချက်အတွက် setup လမ်းညွှန်](../solution/README.md) သည် လိုက်နာရန် အတည်ပြုထားသော လမ်းညွှန်ဖြစ်သည်။
ဒေါင်းလုဒ်လုပ်ခြင်းနှင့် cloud ဝန်ဆောင်မှုများ စီစဉ်ပေးခြင်းအတွက် အချိန်မပါဘဲ lab အတွက် ၄၅–၉၀ မိနစ် ခွဲထားပါ။
ဖတ်ပါ [လုံခြုံရေး](../02-Security/README.md) ကို အရင်ဖတ်ပြီး Python, Git နှင့်
editor တစ်ခုကို အသင့်ထားပါ။ Offline လေ့ကျင့်ခန်းအတွက် database နှင့် Azure သည် ရွေးချယ်နိုင်သည်။

## သင်ယူမှု ရည်မှန်းချက်များ

- ဖွံ့ဖြိုးရေးကိရိယာများကို တပ်ဆင်ပြီး ပြင်ဆင်သတ်မှတ်ရန်။
- ရွေးချယ်နိုင်သော provider လေ့ကျင့်ခန်းများအတွက် လိုအပ်သော Azure အရင်းအမြစ်များကို စီစဉ်ပေးရန်။
- PostgreSQL နှင့် ရွေးချယ်နိုင်သော container များကို ပြင်ဆင်ရန်။
- MCP ကို အသုံးမပြုမီ ချိတ်ဆက်မှုကို စစ်ဆေးအတည်ပြုရန်။
- ပြင်ဆင်သတ်မှတ်မှုနှင့် dependency ဆိုင်ရာ အမှားများကို ဖြေရှင်းရန်။
- ဖိုင်ဖွဲ့စည်းပုံနှင့် ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်ကို နားလည်ရန်။

## Offline ဖြင့် စတင်ပါ

ပံ့ပိုးထားသော CPython ဗားရှင်းကို အောက်ပါနေရာမှ တပ်ဆင်ပါ
[Python ဒေါင်းလုဒ်များ](https://www.python.org/downloads/release/python-31317/).
Git နှင့် editor တစ်ခုကို အသုံးပြုပါ။ PowerShell ဖြင့် repository ၏ root မှ—

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Interpreter က ဖော်ပြသည်မှာ `3.13.17`ဖြစ်ကြောင်း အတည်ပြုပါ။ Offline စမ်းသပ်မှုအစုံသည် အမှန်တကယ် MCP SDK နှင့်အတူ စမ်းသပ်မှုအတွက်သာ သုံးသော
ပြင်ပ dependency များကို အသုံးပြုသည်။ ၎င်းအတွက် database/သို့မဟုတ် cloud
အထောက်အထားများ မလိုအပ်ပါ။
`TEST_DATABASE_URL`ကို မရရှိပါက live RLS စမ်းသပ်မှုကို ကျော်သွားခြင်းမှာ မျှော်လင့်ထားသည့် အပြုအမူဖြစ်ပြီး၊ RLS အောင်မြင်သည်ဟု မဆိုလိုပါ။

macOS နှင့်/Linux တွင် အလားတူ command များကို အသုံးပြုပြီး `.venv/bin/python` အစား
Windows executable လမ်းကြောင်းနှင့် သင့် shell ၏ directory/ပတ်ဝန်းကျင်ဆိုင်ရာ syntax ကို အသုံးပြုပါ။
Package ဒေါင်းလုဒ်ပြဿနာကို ဖြေရှင်းရန် certificate စစ်ဆေးမှုကို မပိတ်ပါနှင့်။

## တကယ့် database တစ်ခုကို ပြင်ဆင်သတ်မှတ်ပါ

တစ်ခုကို အသုံးပြုပါ **သီးသန့်ထားပြီး စွန့်ပစ်နိုင်သော** pgvector တပ်ဆင်ထားသည့် PostgreSQL database။
PostgreSQL နှင့် pgvector ဗားရှင်း ရရှိနိုင်မှုသည် provider နှင့်
တပ်ဆင်မှုပေါ် မူတည်၍ ကွဲပြားသည်။
[database lab](../04-Database/README.md) ကို အသုံးပြုပြီး schema ဖန်တီးခြင်း၊ seed data ထည့်ခြင်းနှင့်
ကန့်သတ်ထားသော login တစ်ခု ဖန်တီးပါ။ Transport Layer Security (TLS) သည် ကွန်ရက်ပေါ်ရှိ
app နှင့် database ဝန်ဆောင်မှုကြား အသွားအလာကို ကာကွယ်ပေးသည်။

ကူးယူပါ `.env.example` သို့ `.env` သင့်ကိုယ်ပိုင် configuration ကို ကိုးကားရန်။ Python သည်
ဤဖိုင်ကို အလိုအလျောက် မဖတ်ပါ။ တန်ဖိုးများကို shell မှတစ်ဆင့် သို့မဟုတ် သင့်
host ၏ environment/လျှို့ဝှက်ချက် စီမံခန့်ခွဲမှုစနစ်မှတစ်ဆင့် ပေးပါ။ `.env` ကို Git မှ လျစ်လျူရှုထားပြီး
container build context မှ ဖယ်ထုတ်ထားသည်။ Environment variable ဆိုသည်မှာ process တစ်ခုထံ ပေးထားသော အမည်တပ်တန်ဖိုးဖြစ်ပြီး၊ data source name
ဆိုသည်မှာ (DSN) database နှင့်
login ကို သတ်မှတ်ပေးသော connection string ဖြစ်သည်။

သတ်မှတ်ပါ `DATABASE_URL` ကို ကန့်သတ်ထားသော runtime login ၏ DSN အဖြစ် သတ်မှတ်ပြီး၊
`ALLOWED_STORES=seattle` ကို ယုံကြည်စိတ်ချရသော process configuration တွင် သတ်မှတ်ပါ။ စကားဝှက်များကို
command history သို့မဟုတ် Git ဖြင့် ခြေရာခံထားသော ဖိုင်ထဲတွင် မထည့်ပါနှင့်။ VS Code တွင်
အတွင်းရှိ prompt ကို အသုံးပြုသော configuration ကို အသုံးပြုပါ [lab 09](../09-VS-Code/README.md).

## လိုအပ်မှသာ Microsoft Foundry ကို ထည့်သွင်းပါ

sales/schema/health ကိရိယာများအတွက် embedding deployment မလိုအပ်ပါ။ Search နှင့်
ingestion အတွက် လိုအပ်သည်။ သင့်အဖွဲ့အစည်း၏ အတည်ပြုထားသော စီစဉ်ပေးမှု လုပ်ငန်းစဉ်ကို အသုံးပြု၍—

1. ရည်ရွယ်ထားသော Azure subscription၊ region၊ resource group နှင့် budget ကို ရွေးပါ။
1. Microsoft Foundry တွင် Azure OpenAI resource တစ်ခုကို စီစဉ်ပေးပြီး
   နမူနာက တောင်းဆိုထားသော 1536 dimensions ကို ပံ့ပိုးသည့် embedding model တစ်ခုကို deploy လုပ်ပါ။
1. runtime/ingestion identity ကို လိုအပ်သည့် အနည်းဆုံးအခွင့်အရေးသာ ပေးပါ၊ ဥပမာ
   `Cognitive Services OpenAI User`ထို resource အတွက်သာ သတ်မှတ်ထားသော
1. သတ်မှတ်ပါ `AZURE_OPENAI_ENDPOINT` ကို resource endpoint အဖြစ်၊
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` ကို **သင့် deployment အမည်**.
1. အဖြစ် သတ်မှတ်ပါ။ အတည်ပြုထားသော Azure CLI identity ဖြင့် စက်တွင်းတွင် sign in လုပ်ပါ၊ သို့မဟုတ် အတည်ပြုထားသော Azure ပတ်ဝန်းကျင်တွင် managed
   identity ကို အသုံးပြုပါ။

Resource endpoint သည် Foundry project URL မဟုတ်ပါ။ Model
deployment ၏ အမည်၊ ရရှိနိုင်မှု၊ token ကန့်သတ်ချက်များ သို့မဟုတ် ကုန်ကျစရိတ်ကို နမူနာတစ်ခုမှ ခန့်မှန်းမထားပါနှင့်။
လိုက်နာပါ [လက်ရှိ embeddings လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Cloud ဝန်ဆောင်မှုများ စီစဉ်ပေးခြင်းနှင့် ကုန်ကျစရိတ်ကျသင့်သော API ခေါ်ဆိုမှုများသည် ရွေးချယ်နိုင်သော လေ့ကျင့်ခန်းများဖြစ်ပြီး၊
မူလစမ်းသပ်မှု command တွင် မပါဝင်ပါ။

## ရွေးချယ်နိုင်သော container လုပ်ငန်းစဉ်

အသုံးပြုပါ [ပေးထားသော Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ကို စက်တွင်း stdio ဖြင့်
package ပြုလုပ်သည့် လေ့ကျင့်ခန်းအဖြစ်။ မလုပ်ဆောင်မီ ဖတ်ပါ [deployment ကန့်သတ်ချက်များ](../10-Deployment/README.md)
။ Offline လမ်းကြောင်းအတွက် Docker တပ်ဆင်ခြင်း၊ virtualization ဖွင့်ခြင်း သို့မဟုတ်
cloud အခြေခံအဆောက်အအုံကို deploy လုပ်ခြင်း မလိုအပ်ပါ။

## အလွှာတစ်ခုချင်းစီကို သီးခြားစစ်ဆေး၍ ပြဿနာဖြေရှင်းပါ

| လက္ခဏာ | စစ်ဆေးရန် |
| --- | --- |
| SDK import အမှား | ရွေးချယ်ထားသော interpreter နှင့် `mcp==2.3.0` ထိုပတ်ဝန်းကျင်အတွင်းရှိမှုကို အတည်ပြုပါ။ |
| လိုအပ်သော environment variable မရှိခြင်း | ယုံကြည်စိတ်ချရသော `DATABASE_URL` နှင့် `ALLOWED_STORES`တို့ကို ပေးပါ။ ခွင့်ပြုချက်များလွန်းသော မူလတန်ဖိုးများကို မထည့်ပါနှင့်။ |
| Database ဝင်ရောက်အသုံးပြုမှု မအောင်မြင်ခြင်း | စကားဝှက်၊ TLS၊ ကွန်ရက်လမ်းကြောင်း၊ role အဖွဲ့ဝင်ဖြစ်မှု၊ schema နှင့် pgvector တပ်ဆင်ထားမှုတို့ကို သီးခြားစီ စစ်ဆေးပါ။ |
| အစီရင်ခံစာတွင် ရလဒ်မရှိခြင်း | ဖန်တီးထားသော seed data၊ ရက်စွဲများနှင့် ခွင့်ပြုထားသော store ကို စစ်ဆေးပါ။ RLS ကို မပိတ်ပါနှင့်။ |
| Provider 401/403 | သီးခြား provider token audience နှင့် identity ၏ resource အတိုင်းအတာသတ်မှတ်ထားသော role ကို စစ်ဆေးပါ။ |
| Provider 404 | Resource endpoint နှင့် အမှန်တကယ် deployment အမည်ကို စစ်ဆေးပါ။ |
| Vector dimension အမှား | Schema၊ ingestion၊ query vector များနှင့် deployment configuration တို့ ကိုက်ညီမှုရှိမရှိ စစ်ဆေးပါ။ Model ပြောင်းပြီးနောက် data ကို ပြန်လည် ingest လုပ်ပါ။ |
| Host က ပရိုတိုကော အဟောင်းကို အသုံးပြုနေခြင်း | Host ကို အပ်ဒိတ်လုပ်ပါ သို့မဟုတ် တရားဝင် client ကို အသုံးပြုပါ။ ဤနမူနာကို handshake သို့ ပြန်မပြောင်းပါနှင့်။ |

## လေ့ကျင့်ခန်း

အသစ်ဖန်တီးထားသော virtual environment တွင် offline လမ်းကြောင်းကို လုပ်ဆောင်ပါ။ Interpreter၊
SDK ဗားရှင်း၊ command ရလဒ်နှင့် ကျော်သွားသည့်အရာများကို ရှင်းလင်းစွာ မှတ်တမ်းတင်ပါ။ ထို့နောက်
ပြင်ပဝန်ဆောင်မှုများကို စီစဉ်ပေးမည်၊ မပေးမည် ဆုံးဖြတ်ပါ။ ထိုရလဒ်များကို offline အထောက်အထားများနှင့် သီးခြားထားပါ။

ရလဒ်ကို စစ်ဆေးပါ—pytest သည် အမှားမရှိဘဲ ပြီးဆုံးသင့်သည်။
`TEST_DATABASE_URL`မရှိပါက live database စမ်းသပ်မှုကို ကျော်သွားမည်ဖြစ်ပြီး၊ ထိုကျော်သွားမှုသည်
PostgreSQL isolation အလုပ်လုပ်ကြောင်း သက်သေမဟုတ်ပါ။

## သင်ယူခဲ့သည့်အရာများ

အသုံးဝင်သော setup တစ်ခုသည် cloud deployment ဖြင့်မဟုတ်ဘဲ ပြန်လည်လုပ်ဆောင်နိုင်သော စက်တွင်းစစ်ဆေးမှုဖြင့် စတင်သည်။
[ယခင်: လုံခြုံရေး](../02-Security/README.md) |
[နောက်တစ်ခု: database ဒီဇိုင်း](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->