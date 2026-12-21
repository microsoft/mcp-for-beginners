# လုံခြုံရေးနှင့် multi-tenancy

ဤသင်ခန်းစာသည် ရည်ညွှန်းထားသည်မှာ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython ကို အသုံးပြုပါ **3.13.17**, **mcp 2.3.0**, နှင့် ရွေးချယ်နိုင်သော Inspector **2.18.0**.
လက်ရှိ [authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
နှင့် [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
ကို [လုပ်ဆောင်နိုင်သော app](../solution/README.md).
စတင်ပြင်ဆင်ချိန်နှင့် ဒေါင်းလုဒ်များ မပါဝင်ဘဲ ၄၅–၉၀ မိနစ် အချိန်ပေးပါ။
[architecture lab](../01-Architecture/README.md) ကို အရင်ဖတ်ပါ။ လက်တွေ့ isolation
စစ်ဆေးမှုအတွက်လည်း သီးခြား database လိုအပ်သည် [lab 04](../04-Database/README.md).

## သင်ယူမှုရည်မှန်းချက်များ

- multi-tenant data ခွဲခြားမှုအတွက် RLS ကို အကောင်အထည်ဖော်ပြီး စစ်ဆေးပါ။
- Microsoft Entra ID ဖြင့် authentication နှင့် authorization ကို ဒီဇိုင်းဆွဲပါ။
- သင့်လျော်သော data protection ဖြင့် audit logging ကို စီစဉ်သတ်မှတ်ပါ။
- application နှင့် database တစ်လျှောက် defense in depth ကို အသုံးချပါ။
- စနစ်တကျ စမ်းသပ်မှုများဖြင့် ထိန်းချုပ်မှုများကို အတည်ပြုပါ။
- လုံခြုံရေးဖြစ်ရပ်များကို စောင့်ကြည့်ပြီး တုံ့ပြန်မှုလုပ်ထုံးလုပ်နည်း သတ်မှတ်ပါ။

## ယုံကြည်မှုနယ်နိမိတ် သတ်မှတ်ခြင်း

ပေးပို့ထားသော app သည် **stdio သီးသန့်ဖြစ်သည်**. ၎င်း၏ယုံကြည်စိတ်ချရသော ဒေသတွင်း operator က ပေးသည်
`DATABASE_URL` နှင့် `ALLOWED_STORES`။ Tool arguments၊ elicitation တုံ့ပြန်ချက်များ၊
client metadata နှင့် ရယူထားသော product စာသားများကို ယုံကြည်၍မရပါ။ ၎င်းတို့ထဲမှ မည်သည့်အရာကမျှ principal ၏ allowlist ထဲသို့ store
တစ်ခု ထည့်၍မရပါ။ ဒေသတွင်း security boundary တစ်ခုစီအတွက် သီးခြား process နှင့် ကန့်သတ်ထားသော database
အထောက်အထားကို အသုံးပြုပါ။

`Principal.authorize` သည် tool လုပ်ဆောင်မှုတိုင်းတွင် database/provider
ထံ မဝင်ရောက်မီ လုပ်ဆောင်သည်။ MRTR သည် မရှိသေးသော store ရွေးချယ်မှုကိုသာ ရယူပြီး ဝင်ရောက်ခွင့်ကို မပေးပါ။
ခေါ်ဆိုသူသည် မိမိစိတ်ကြိုက် elicitation တုံ့ပြန်ချက် ပေးပို့နိုင်သောကြောင့် ရွေးချယ်ပြီးနောက် authorization ကို
ထပ်မံလုပ်ဆောင်သည်။ ယခင် tool ခေါ်ဆိုမှု၊ discovery တုံ့ပြန်ချက်၊ ချိတ်ဆက်မှု
သို့မဟုတ် ဖတ်ရှု၍မရသော ဆက်လက်လုပ်ဆောင်မှုအခြေအနေတို့သည် မည်သူမည်ဝါဖြစ်ကြောင်း သက်သေမဟုတ်ပါ။

## Database ထိန်းချုပ်မှုအလွှာများ ထည့်သွင်းပါ

ပြန်လည်သုံးသပ်ရန် [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ကို
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. ပိုင်ရှင်မဟုတ်၊ superuser မဟုတ်သော runtime login ကို အသုံးပြုပြီး ၎င်းတွင် `mcp_reader`,
   မရှိစေရပါ `BYPASSRLS`၊ ထို့ပြင် ရေးသားခွင့် သို့မဟုတ် schema ဖန်တီးခွင့်လည်း မရှိစေရပါ။
1. embeddings
   နှင့် line items အပါအဝင် tenant ပိုင် table တိုင်းတွင် RLS ကို ဖွင့်ပြီး မဖြစ်မနေ အသုံးပြုစေပါ။ Composite foreign key များတွင် tenant key ပါဝင်ရမည်။
1. မရှိသောအခါ ပိတ်ဆို့သည့်ပုံစံဖြင့် SELECT policy များကို အသုံးပြု၍/မရှိသော store setting
1. ဖြင့် context သတ်မှတ်မီ read-only transaction ကို ဖွင့်ပါ။
   `set_config('app.store_id', $1, true)`.
1. query တန်ဖိုးတိုင်းကို bind လုပ်ပါ။ ခေါ်ဆိုသူပေးသော SQL သို့မဟုတ် မည်သည့်
   table/column identifier များအစား အမည်သတ်မှတ်ထားသော operation များကိုသာ ဖော်ပြပါ။
1. ရက်စွဲအပိုင်းအခြား၊ ရလဒ်အရေအတွက်၊ pool အရွယ်အစားနှင့် လုပ်ဆောင်ချိန်ကို ကန့်သတ်ပါ။

စိတ်ကြိုက် PostgreSQL setting သည် **authentication ယန္တရား မဟုတ်ပါ**. database login ကို ကိုင်ဆောင်ထားသူ
မည်သူမဆို ၎င်းကို သတ်မှတ်နိုင်သည်။ Application သည် ၎င်း၏
database အထောက်အထားကို လျှို့ဝှက်ထားရမည်၊ ခွင့်ပြုချက်မရှိသော store များကို ပယ်ချရမည်၊ မည်သည့်
SQL လမ်းကြောင်းကိုမျှ မဖော်ပြရပါ။ ချိုးဖောက်ခံထားရသော application မှ ပိုမိုကောင်းမွန်စွာ ကာကွယ်ရန်
tenant သီးခြား အထောက်အထားများ၊/database များ သို့မဟုတ် database က အတည်ပြုသည့် identity mapping ကို အသုံးပြုပါ။

`FORCE ROW LEVEL SECURITY` သည် superuser များ သို့မဟုတ် `BYPASSRLS` role များကို ကန့်သတ်မထားပါ။
Provisioning နှင့် ingestion အတွက် သီးခြား operator အခွင့်အာဏာကို အသုံးပြုပါ။ ထို
အထောက်အထားများကို MCP host configuration ထဲသို့ ဘယ်တော့မှ မထည့်ပါနှင့်။ ဤနမူနာသည် စိတ်ကူးဖန်တီးထားသော customer
အမည်များကိုသာ ဖတ်ရှုသည်။ PII ထည့်သွင်းပါက data အမျိုးအစားခွဲခြားခြင်းနှင့် ထိန်းသိမ်းထားမည့်ကာလကို ပြန်လည်သုံးသပ်ရမည်။

## Remote HTTP authorization နယ်နိမိတ်ကို ဒီဇိုင်းဆွဲခြင်း

ဒေသတွင်း principal တစ်ခုတည်းသည် Azure Container Apps သို့မဟုတ် မျှဝေသုံး HTTP
server အတွက် မလုံလောက်ပါ။ OAuth သည် token များကို အသုံးပြု၍ ဝင်ရောက်ခွင့်ကို ကိုယ်စားလှယ်အဖြစ် ပေးသည်။ **ထုတ်ပေးသူ** တစ်ဦးက token တစ်ခု ဖန်တီးပြီး
၎င်း၏ **လက်ခံသူ** သည် ရည်ရွယ်ထားသော လက်ခံသူကို သတ်မှတ်ပေးသည်။ Proof Key for Code
Exchange (PKCE) သည် authorization code ကို တောင်းဆိုခဲ့သော client နှင့် ချိတ်ဆက်ပေးသည်။
Cross-site request forgery (CSRF) သည် browser ကို မလိုလားအပ်သော request ပြုလုပ်စေရန် လှည့်စားသည်။
server-side request forgery (SSRF) သည် server ကို မလိုလားအပ်သော
နေရာသို့ request ပို့စေရန် လှည့်စားသည်။ DNS rebinding သည် အမည်ဖြေရှင်းမှုရလဒ်များကို ပြောင်းလဲ၍
request ကို မရည်ရွယ်ထားသော လိပ်စာသို့ ပြန်ညွှန်သည်။ Transport Layer Security (TLS) သည်
ကွန်ရက်အသွားအလာကို ကာကွယ်ပေးသည်။ Endpoint ကို ဖော်ထုတ်မီ အောက်ပါထိန်းချုပ်မှုများကို ပြည့်စုံအောင် လုပ်ဆောင်ပါ။

| ကဏ္ဍ | လိုအပ်သော ဒီဇိုင်း |
| --- | --- |
| ကာကွယ်ထားသော resource ရှာဖွေမှု | RFC 9728 metadata နှင့် အသုံးဝင်သော `WWW-Authenticate` challenge ကို ထုတ်ပြန်ပါ။ Client များသည် RFC 8414 သို့မဟုတ် OpenID Connect discovery မှတစ်ဆင့် ယုံကြည်စိတ်ချရသော authorization-server metadata ကို ရှာဖွေရမည်။ |
| Authorization code flow | OAuth 2.1၊ S256 ပါသော PKCE၊ တိကျစွာ ကိုက်ညီသော redirect URI၊ CSRF ကာကွယ်မှုနှင့် တစ်ကြိမ်သာသုံးနိုင်ပြီး သက်တမ်းတိုသော state ကို အသုံးပြုပါ။ |
| Resource indicators | RFC 8707 ကို `resource` authorization နှင့် token request နှစ်ခုစလုံးတွင် ထည့်သွင်းပြီး canonical MCP server URI ကို သတ်မှတ်ပါ။ |
| Token အတည်ပြုခြင်း | request တိုင်းတွင် signature၊/algorithm၊ ယုံကြည်စိတ်ချရသော issuer၊ MCP server audience၊ သက်တမ်းကုန်ဆုံးချိန်၊/not-before နှင့် operation အလိုက် scope များကို စစ်ဆေးပါ။ အတည်ပြုထားသော identity ကို server ဘက်တွင် store များနှင့် ချိတ်ဆက်ပါ။ |
| Issuer တုံ့ပြန်ချက် အတည်ပြုခြင်း | PKCE request နှင့်အတူ အတည်ပြုထားသော မျှော်မှန်း issuer ကို မှတ်တမ်းတင်ပါ။ ပါရှိလာသော `iss` တန်ဖိုးကို token endpoint သို့ code မပို့မီ—error တုံ့ပြန်ချက်များတွင်ပါ—တိတိကျကျ နှိုင်းယှဉ်ပါ။ `iss` မရှိပါက ပယ်ချပါ `authorization_response_iss_parameter_supported=true`metadata က |
| ကို ကြေညာထားပါက၊ မကြေညာထားဘဲ မပါရှိပါက specification အရ ဆက်လက်လုပ်ဆောင်နိုင်သည်။ Issuer string ကို ပုံမှန်ပုံစံပြောင်းခြင်း မလုပ်ပါနှင့်။ | Client မှတ်ပုံတင်ခြင်း (Client ID Metadata Documents) CIMD |
| သို့မဟုတ် ပံ့ပိုးပေးထားသည့်အတိုင်း ကြိုတင်မှတ်ပုံတင်ခြင်းကို ဦးစားပေးပါ။ Dynamic Client Registration ကို မသုံးရန် အကြံပြုထားပြီး နမူနာအသစ်တွင် ပုံမှန်ရွေးချယ်မှု မဟုတ်ပါ။ ရယူထားသော metadata ကို ယုံကြည်၍မရသည့်အရာအဖြစ် သဘောထားပြီး SSRF နှင့် DNS rebinding ကို ကာကွယ်ပါ။ | နောက်ဆင့်အထောက်အထားများ/Client ၏ MCP access token ကို PostgreSQL သို့မဟုတ် Foundry သို့ ဘယ်တော့မှ လက်ဆင့်ကမ်းမပေးပါနှင့်။ သင့်တော်သော scope သီးခြားပါသည့် downstream token |
| အထောက်အထားကို ရယူပါ။ | ကွန်ရက်နယ်နိမိတ် |
| TLS ကို အသုံးပြုပါ၊ Host နှင့် Origin ကို ရှင်းလင်းသတ်မှတ်ထားသော allowlist များနှင့် စစ်ဆေးပါ၊ မမှန်ကန်သော origin များကို ပယ်ချပါ၊ DNS resolution ကို ကာကွယ်ပါ၊ ဒေသတွင်း listener များကို loopback တွင်သာ ထားပါ။ Origin မပါရှိခြင်းသည် authentication မဟုတ်ပါ။ | သဘောတူညီချက်နှင့် scope |

အနည်းဆုံးလိုအပ်သော အခွင့်အရေးကို တောင်းခံပြီး လက်ရှိ operation အတွက်သာ ထပ်ဆင့်အတည်ပြုမှု တောင်းပါ။ Proxy တစ်ခုသည် ပြင်ပအဖွဲ့အစည်းထံ authorization မပေးမီ client တစ်ခုချင်းစီ၏ user သဘောတူညီချက် လိုအပ်သည်။
SDK ၏ လက်ရှိ stateless Streamable HTTP အထောက်အပံ့နှင့် လက်ရှိ protocol ကို အသုံးပြုပါ။ Raw HTTP request များတွင် ကိုက်ညီသော routing header များ (`Mcp-Method`,
နှင့် `Mcp-Name` အမည်သတ်မှတ်ထားသော operation များအတွက်)၊ version metadata နှင့် Authorization ကို
request
တိုင်းတွင် ထည့်သွင်းပါ။ Handshake၊ session ID၊ legacy SSE endpoint `logging/setLevel` သို့မဟုတ် persistent setting ကို ပြန်လည်မထည့်ပါနှင့်။

ဤသင်ခန်းစာတွင် remote နယ်နိမိတ်ကို ဖော်ပြထားသော်လည်း app တွင် token
အတည်ပြုစစ်ဆေးသူ သို့မဟုတ် cloud endpoint မပါဝင်ပါ။ တကယ့် deployment တစ်ခုတွင် authorization-server၊ gateway နှင့် Entra
တို့၏ အပြန်အလှန်လုပ်ဆောင်နိုင်မှုကို အနုတ်လက္ခဏာစမ်းသပ်မှုများအပါအဝင် စမ်းသပ်ပါ။

## Audit လုပ်ပြီး အတည်ပြုပါ

authorization ပယ်ချမှုများ၊ tool ရလဒ်၊ ကြာချိန်
နှင့် အရေးမကြီးသော correlation identifier တို့အတွက် operator audit event များကို ထိန်းသိမ်းပါ။ ဝင်ရောက်ခွင့်နှင့် ထိန်းသိမ်းကာလကို ကန့်သတ်ပါ။
bearer token၊ connection string၊ argument အပြည့်အစုံ၊ product
embedding များ သို့မဟုတ် customer data များကို log မလုပ်ပါနှင့်။ Log message သည် စုံစမ်းစစ်ဆေးရန် အထောက်အထားသာဖြစ်ပြီး
PostgreSQL က ဝင်ရောက်ခွင့်ကို ပယ်ချခဲ့ကြောင်း သက်သေမဟုတ်ပါ။

လုပ်ဆောင်ပါ [အော့ဖ်လိုင်းစမ်းသပ်မှုများ](../solution/README.md#run-without-external-services)
ကို အသုံးပြု၍ ပယ်ချထားသော store များနှင့် MRTR ပယ်ဖျက်မှုကို စမ်းသပ်ပါ။
[တိုက်ရိုက် database စမ်းသပ်မှု](../solution/README.md#verify-real-postgresql-isolation)
ဖြင့် အမှန်တကယ် RLS၊ pool ပြန်လည်အသုံးပြုမှု၊ rollback နှင့် read-only အခွင့်အရေးများကို စမ်းသပ်ပါ။ Mock များသည် application contract ကိုသာ စမ်းသပ်ပြီး
SQL parsing စမ်းသပ်မှုများသည် syntax ကိုသာ စမ်းသပ်သည်။

## စမ်းသပ်လေ့ကျင့်ပါ

ယုံကြည်၍မရသော tool ခေါ်ဆိုသူ၊ ချိုးဖောက်ခံထားရသော host၊ အန္တရာယ်ရှိသော product ဖော်ပြချက်၊
ပေါက်ကြားသွားသော database အထောက်အထားနှင့် မှားယွင်းသတ်မှတ်ထားသော operator role တို့ပါဝင်သည့် threat table တစ်ခု ဖန်တီးပါ။
တစ်ခုစီအတွက် ကာကွယ်မှု၊ ရှာဖွေသိရှိမှု၊ ကျန်ရှိသောအန္တရာယ်နှင့် တာဝန်ရှိသူကို ဖော်ထုတ်ပါ။

Remote authorization အတွက် audience မှားခြင်း၊ သက်တမ်းကုန် token၊ issuer မှားခြင်း၊ ပါရှိနေသော်လည်း မကိုက်ညီသော
တန်ဖိုး၊ `iss`ကြေညာထားသော်လည်း မပါရှိသော `iss`,
၊ ယုံကြည်၍မရသော Origin၊ ပြန်လည်ရုပ်သိမ်းထားသော store ဝင်ရောက်ခွင့်နှင့် tenant မတူသည့် handle ပြန်သုံးမှုတို့အတွက် အနုတ်လက္ခဏာစမ်းသပ်မှုအစီအစဉ်များ ထည့်ပါ။
မျှော်မှန်းထားသော HTTP/protocol ချို့ယွင်းမှုကို မှတ်တမ်းတင်ပြီး downstream call မဖြစ်ခဲ့ကြောင်း အတည်ပြုပါ။

သင်၏ threat table ကို စစ်ဆေးပါ။ Runtime database အထောက်အထား ပေါက်ကြားခြင်းသည် database setting တစ်ခုတည်းဖြင့် store ကို အတည်ပြုမပေးနိုင်သောကြောင့် ကျန်ရှိသော
အန္တရာယ်ဖြစ်သည်။ Tool ခေါ်ဆိုမှုကို ပယ်ချပါက repository သို့မဟုတ် provider ထံ မရောက်သင့်ပါ။
ထံ မရောက်သင့်ပါ။

ဖြစ်ရပ်တစ်ခု ဖြစ်ပွားပါက ဝင်ရောက်ခွင့်ကို ကန့်သတ်ပါ၊ အမည်ဖော်မပြသော သက်သေများကို ထိန်းသိမ်းပါ၊ သက်ရောက်မှုရှိသော
အထောက်အထားများ/နှင့် handle များကို အတည်ပြုထားသော လုပ်ငန်းစဉ်အတိုင်း ပြန်လည်ရုပ်သိမ်းပါ၊ tenant နယ်နိမိတ်များကို အတည်ပြုပါ၊
ထို့နောက် repository ၏ [လုံခြုံရေးမူဝါဒ](../../SECURITY.md)ကို လိုက်နာပါ။
မထုတ်ပြန်ရသေးသော အားနည်းချက်အသေးစိတ်များကို အများပြည်သူထံ မထုတ်ပြန်ပါနှင့်။

## သင်ယူခဲ့သည့်အရာများ

Authentication သည် မည်သူခေါ်ဆိုနေသည်ကို သတ်မှတ်ပေးပြီး၊ authorization သည် လုပ်ဆောင်နိုင်သည့် operation များကို ကန့်သတ်ပေးသည်။
RLS သည် ထပ်ဆောင်း database ထိန်းချုပ်မှုတစ်ခုကို ပေးသည်။
[ယခင်သင်ခန်းစာ៖ architecture](../01-Architecture/README.md) |
[နောက်သင်ခန်းစာ៖ environment setup](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->