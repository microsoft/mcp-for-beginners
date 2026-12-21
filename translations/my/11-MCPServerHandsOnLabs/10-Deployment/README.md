# Deployment နည်းဗျူဟာများ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython **3.13.17**, **mcp 2.3.0**, နှင့် ရွေးချယ်နိုင်သော Inspector **2.18.0**.
ဤအဆင့်တွင် [ဒေသတွင်း shared app](../solution/README.md)ကို package လုပ်ပြီး၊
အဝေးမှ deployment အတွက် သီးခြား acceptance လေ့ကျင့်ခန်းတစ်ခုကို သတ်မှတ်ထားသည်။
setup နှင့် provisioning အချိန်မပါဘဲ ၄၅–၉၀ မိနစ်ခန့် အချိန်ပေးပါ။
[စမ်းသပ်ခြင်း](../08-Testing/README.md) ကို အရင်ဖတ်ပါ။ ရွေးချယ်နိုင်သော image ကို တည်ဆောက်ရန်
Docker လိုအပ်သည်။ တကယ့် database ကို အသုံးပြုရန် lab 04 လိုအပ်သည်။ အဝေးမှ deployment သည် ဒီဇိုင်း
လေ့ကျင့်ခန်းဖြစ်ပြီး ထပ်မံအကောင်အထည်ဖော်မှုနှင့် အတည်ပြုထားသော Azure အရင်းအမြစ်များ လိုအပ်သည်။

## သင်ယူမှုရည်မှန်းချက်များ

- multi-stage container build ဖြင့် server ကို package လုပ်ပါ။
- လုံခြုံသော networking ဖြင့် Azure Container Apps deployment ကို စီစဉ်ပါ။
- PostgreSQL availability နှင့် recovery ကို သတ်မှတ်ပါ။
- deployment pipeline များနှင့် promotion gate များကို ဒီဇိုင်းဆွဲပါ။
- တိုင်းတာထားသော resource ကန့်သတ်ချက်များအလိုက် ချဲ့ထွင်ပါ။
- deployment များကို စောင့်ကြည့်ပြီး rollback ကို လေ့ကျင့်ပါ။

## stdio app ကို package လုပ်ပါ

ဖတ်ရှုပါ [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) နှင့်
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore)။ Build တွင် CPython 3.13.17 ကို အသုံးပြုပြီး၊
build-stage virtual environment ထဲတွင် သတ်မှတ်ထားသော direct dependency များကို ထည့်သွင်းကာ၊
runtime source ကိုသာ non-root final image သို့ ကူးယူသည်။ ၎င်းသည် အောက်ပါတို့ကို ဖယ်ထုတ်ထားသည်- `.env`,
test ဖိုင်များ၊ cache များနှင့် ဒေသတွင်း virtual environment။

Docker ကို ထည့်သွင်းရန် ရွေးချယ်ထားသော စက်တွင် `solution`မှ အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

ဒုတိယ command သည် MCP client ကို စောင့်ဆိုင်းနေသော stdio process ဖြစ်သည်။ ၎င်းသည်
port တစ်ခုကို မဖွင့်ပေးသကဲ့သို့ HTTP service တစ်ခုကိုလည်း မဖန်တီးပါ။ သင့်တော်သော host တစ်ခုမှ ၎င်းကို စတင်ခိုင်းပါ
`docker run --rm --interactive` environment forwarding ဖြင့်၊ သို့မဟုတ် တောင်းဆိုချက်များကို
test client မှတစ်ဆင့် ပေးပို့ပါ။ stdio framing ကို ပျက်စီးစေနိုင်သည့် pseudo-TTY ကို မသုံးပါနှင့်။

database သို့ ချိတ်ဆက်နိုင်သည့် လမ်းကြောင်းသည် **container အတွင်းမှ**; container
`localhost` သည် host ၏ PostgreSQL listener မဟုတ်ပါ။ အတည်ပြုထားသော private
connection နှင့် သင့်လျော်သော TLS configuration ကို အသုံးပြုပါ။ ဥပမာကို ချိတ်ဆက်နိုင်စေရန်သာ
shared database ကို interface အားလုံးတွင် မဖွင့်ပါနှင့်။

sales/schema/၏ health tool များတွင် provider အထောက်အထားများ မလိုအပ်ပါ။ Container
search တွင် ထပ်မံ၍ အတည်ပြုထားသော noninteractive Entra အထောက်အထား သို့မဟုတ်
သင့်လျော်သော host ပေါ်ရှိ managed identity လိုအပ်သည်။ developer ၏ host ပေါ်မှ Azure CLI login သည်
image အတွင်းသို့ အလိုအလျောက် မရောက်ရှိပါ။ အထောက်အထားများကို image layer များထဲ ဘယ်တော့မှ မထည့်ပါနှင့်။

သင့်ပတ်ဝန်းကျင်တွင် container ကို build လုပ်၊ run လုပ်ပြီး scan လုပ်ပါ။ syntax မှန်ကန်သော
Dockerfile တစ်ခုရှိခြင်းသည် base image၊ binary wheel များ သို့မဟုတ် container network
အားလုံးသော platform များတွင် အလုပ်လုပ်ကြောင်း သက်သေမပြပါ။

## အဝေးမှ Container Apps deployment ကို ဒီဇိုင်းဆွဲပါ

Azure Container Apps သည် ingress/listener workload ကို မျှော်လင့်သည်။ stdio process
သည် network server မဟုတ်ပါ။ ဤ image ကို public ingress နောက်တွင် deploy လုပ်ပြီး
အလုပ်လုပ်သော MCP endpoint ဟု မခေါ်ပါနှင့်။ **Ingress** သည် network
တောင်းဆိုချက်များ service ထဲသို့ ဝင်လာသည့် လမ်းကြောင်းဖြစ်ပြီး၊ **listener** သည် ထိုတောင်းဆိုချက်များကို port တစ်ခုတွင် လက်ခံသည်။

အဝေးမှ extension လေ့ကျင့်ခန်းအတွက်၊ ပထမဦးစွာ
[HTTP authorization boundary](../02-Security/README.md#design-a-remote-http-authorization-boundary).
ကို အကောင်အထည်ဖော်ပြီး စမ်းသပ်ပါ။ request တစ်ခုစီအလိုက် သတ်မှတ်ထားသော
identity ပါသည့် official SDK ၏ လက်ရှိ stateless Streamable HTTP app ကို အသုံးပြုပါ။ လိုအပ်သည့်အတိုင်း authorization metadata ကို အများမြင်နိုင်အောင်ထားပြီး tool route များကို ကာကွယ်ပါ။
Host/နှင့် Origin ကို သင့်လျော်သော layer တွင် စစ်ဆေးအတည်ပြုပါ။ connection
affinity၊ session cookie သို့မဟုတ် instance အားလုံးအတွက် သတ်မှတ်ထားသော tenant ကို authority သယ်ဆောင်ရန် မသုံးပါနှင့်။

အတည်ပြုထားသော Azure tooling နှင့် ပြန်လည်သုံးသပ်ထားသော infrastructure template ကို အသုံးပြု၍-

1. ရည်ရွယ်ထားသော subscription၊/resource group၊ region၊ private network၊
   registry နှင့် budget ကို ရွေးချယ်ပါ။ အရင်းအမြစ်များ မဖန်တီးမီ အဆိုပြုထားသော ပြောင်းလဲမှုများကို ပြန်လည်သုံးသပ်ပါ။
1. image တစ်ခုကို build လုပ်ပြီး/authenticated HTTP extension အတွက် scan လုပ်ပါ။ ၎င်း၏ မပြောင်းလဲနိုင်သော
   digest၊ dependency resolution၊ source revision နှင့် protocol အထောက်အထားများကို မှတ်တမ်းတင်ပါ။
1. private connectivity နှင့် TLS ကို အသုံးပြု၍ PostgreSQL Flexible Server ကို provision လုပ်ပါ၊
   အတည်ပြုထားသော pgvector extension ဗားရှင်းကို ဖွင့်ပြီး provisioning၊
   ingestion နှင့် read-only runtime အတွက် သီးခြား identity များ သတ်မှတ်ပါ။
1. Azure OpenAI ဝင်ရောက်အသုံးပြုရန် managed identity နှင့်
   ကျန်ရှိသော အထောက်အထားများအတွက် secret reference များကို သတ်မှတ်ပါ။ connection string များကို source control ထဲ မသိမ်းပါနှင့်။
1. Container Apps listener/၏ target port၊ တိကျစွာ သတ်မှတ်ထားသော ingress policy၊
   request timeout၊ resource ကန့်သတ်ချက်များနှင့် authorization-server metadata ကို သတ်မှတ်ပါ။
1. ကန့်သတ်ထားသော staging ပတ်ဝန်းကျင်သို့ deploy လုပ်ပြီး protocol၊ token၊
   Origin/Host၊ tenant isolation၊ cancellation နှင့် dependency failure စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ။
1. ထိုစစ်ဆေးမှုများ အောင်မြင်ပြီးမှသာ promote လုပ်ပါ။ rollback အတွက် ယခင် image/configuration
   ကို သိမ်းထားပါ။ လေ့ကျင့်ခန်းတွင် မသုံးတော့သော အရင်းအမြစ်များကို အတည်ပြုထားသော လုပ်ငန်းစဉ်အတိုင်း ဖယ်ရှားပါ။

ဤအရာများသည် operator က လမ်းညွှန်ဆောင်ရွက်ရသော လုပ်ငန်းများဖြစ်ပြီး၊ လုပ်ဆောင်ပြီးသား provisioning command များ သို့မဟုတ်
production အတွက် အသင့်ဖြစ်သော infrastructure template မဟုတ်ပါ။ ပုံမှန် lab စမ်းသပ်မှုများက Azure အရင်းအမြစ် သို့မဟုတ် ကုန်ကျစရိတ်ရှိသော
deployment တစ်ခုကို ဖန်တီးမပေးပါ။

## ချဲ့ထွင်မှုနှင့် availability ကို ကန့်သတ်စီမံပါ

ဖြစ်နိုင်ခြေရှိသော connection စုစုပေါင်းကို **replica အရေအတွက်နှင့် pool အများဆုံးအရေအတွက်ကို မြှောက်၍**,
တွက်ချက်ပြီး administration၊ migration နှင့် ingestion အတွက် အပိုဆံ့ဆံ့ထားပါ။ CPU
အရေအတွက်တစ်ခုတည်းအပေါ် မမူတည်ဘဲ တိုင်းတာထားသော concurrent workload၊ pool wait၊ latency နှင့် provider quota အပေါ်
အခြေခံ၍ scale လုပ်ပါ။ provider throttling သို့မဟုတ် database failover ပြီးနောက် retry storm မဖြစ်စေပါနှင့်။

အဖွဲ့အစည်းက သတ်မှတ်ထားသော PostgreSQL high availability (HA),
point-in-time recovery၊
maintenance window နှင့် backup retention ကို ဖွင့်ပါ။ တကယ့် service tier အတိုင်း restore နှင့် failover ကို စမ်းသပ်ပါ။
HA availability ရှိခြင်းသည် application
မှန်ကန်ကြောင်း အာမခံခြင်းမဟုတ်ပါ။ Read-only application transaction များတွင်လည်း လုံခြုံသော retry နှင့်
cancellation policy များ လိုအပ်သည်။

## deployment pipeline တစ်ခု သတ်မှတ်ပါ

CI ကို အသုံးပြု၍ app ကို ထည့်သွင်းပြီး/စမ်းသပ်ပါ၊ SQL/configuration ကို parse လုပ်ပါ၊
image ကို build လုပ်ပြီး scan လုပ်ကာ မပြောင်းလဲနိုင်သော artifact တစ်ခုကို ထုတ်ဝေပါ။ deployment ကို ကာကွယ်ထားသော stage တစ်ခုတွင် ထားပြီး
ပတ်ဝန်းကျင်အလိုက် အတည်ပြုချက်၊ ကန့်သတ်ထားသော identity နှင့် rollback စံနှုန်းများကို တိတိကျကျ သတ်မှတ်ပါ။
ယုံကြည်စိတ်ချရမှုမရှိသော code ကို run နေသည့် job များထံ ကာကွယ်ထားသော secret များကို မပေးပါနှင့်။

deployment ပြီးနောက် tool error rate၊ p95 latency၊ database pool wait၊
provider throttling နှင့် store isolation ငြင်းပယ်မှုများကို စောင့်ကြည့်ပါ။ protocol revision ကို
တကယ့် ingress တွင် ထပ်မံစစ်ဆေးပါ။ local SDK စမ်းသပ်မှုတစ်ခုက gateway အပြုအမူကို သက်သေမပြပါ။

## လက်တွေ့လေ့ကျင့်ခန်း

staging deployment အတွက် လက်ခံမှုမှတ်တမ်းတစ်ခု ရေးသားပါ- source revision၊ image
digest၊ service setting၊ auth issuer၊/audience၊/scope၊ database role၊ replica
နှင့် connection ကန့်သတ်ချက်များ၊ လုပ်ဆောင်ခဲ့သော negative test များ၊ restore အထောက်အထားနှင့် rollback
တာဝန်ခံ။ လိုအပ်သော
စစ်ဆေးမှုများ မပြီးမချင်း deployment ကို production-ready ဟု မဖော်ပြပါနှင့်။

နားလည်မှုကို စစ်ဆေးပါ- ပေးထားသော image သည် stdio ကို အသုံးပြုပြီး HTTP
listener မပါရှိပါ။ public ingress တစ်ခုတည်းဖြင့် ၎င်းကို authenticated MCP server အဖြစ် ပြောင်းလဲ၍ မရပါ။

## ရွေးချယ်နိုင်သည်- တကယ့် replica နှစ်ခုတွင် call တစ်ခုတည်းကို လုပ်ဆောင်ပါ

[တကယ့် replica နှစ်ခုတွင် call တစ်ခုတည်းကို လုပ်ဆောင်ပါ](two-replicas/README.md) (၄၅–၆၀ မိနစ်)
round-robin proxy နောက်တွင် သီးခြား server process နှစ်ခုကို shared store တစ်ခုဖြင့် စတင်ပေးသည်။
အစီအစဉ်အလယ်တွင် replica တစ်ခုကို ပြန်စတင်ပြီး operation key ဖြင့်
ဘေးကင်းစွာ ထပ်ကြိုးစားကာ replica နှစ်ခုလုံးကို ဖြတ်သန်းသည့် W3C trace တစ်ခုကို လိုက်ကြည့်ပြီး တိုင်းတာထားသော
အရေအတွက်များကို ကုန်ကျစရိတ်တွက်ချက်ရာတွင် အသုံးပြုသည်။ Azure Container Apps template သည် ရွေးချယ်နိုင်ပြီး
budget ကန့်သတ်ထားသည်။ အကဲဖြတ်စစ်ဆေးမှုများကို local တွင် လုပ်ဆောင်သည်။

## သင်ယူခဲ့သောအရာများ

Packaging၊ network serving၊ authentication နှင့် cloud operations တို့သည် မတူညီသော
လုပ်ငန်းတာဝန်များဖြစ်သည်။ [ယခင်- VS Code integration](../09-VS-Code/README.md) |
[နောက်တစ်ခု- စောင့်ကြည့်ခြင်း](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->