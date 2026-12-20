# Azure ကို အသုံးပြု၍ OAuth ကာကွယ်မှုပါသော MCP ဖြန့်ချိမှုတစ်ခုကို စီစဉ်ပါ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps သည် ကွန်တိန်နာကို လက်ခံဆောင်ရွက်ပြီး Azure API Management (APIM) သည်
၎င်း၏ MCP endpoint ရှေ့ရှိ gateway ဖြစ်သည်။

**အဆင့် ၅ · အဆင့်မြင့် · ခန့်မှန်းချိန် ၆၀–၁၂၀ မိနစ်**, တပ်ဆင်ပြင်ဆင်ခြင်း၊ ဒေါင်းလုဒ်လုပ်ခြင်း၊
နှင့် cloud provision လုပ်ခြင်းတို့ မပါဝင်ပါ။ ဦးစွာ ပြီးမြောက်အောင်လုပ်ပါ [Module 02 security](../../02-Security/README.md),
နှင့် [local OAuth lesson](README.md)၊ ထို့နောက် [Module 09](../../09-CaseStudy/README.md).
APIM သည် သင့် backend ထံသို့ မရောက်မီ တောင်းဆိုမှုများကို စစ်မှန်ကြောင်းအတည်ပြုကာ လမ်းကြောင်းသတ်မှတ်ပေးနိုင်သော gateway ဖြစ်သည်။ ၎င်းသည်
backend ၏ ခွင့်ပြုချက်စစ်ဆေးမှုများကို အစားမထိုးပါ။
မူလရင်းမြစ်မတူညီသော ရင်းမြစ်များအကြား မျှဝေသုံးစွဲခွင့် (CORS) သည် မည်သည့် browser origin များက
တုံ့ပြန်ချက်များကို ဖတ်ရှုနိုင်သည်ကို ထိန်းချုပ်သည်။ ၎င်းသည် ခွင့်ပြုချက်စစ်ဆေးမှုကို အစားမထိုးပါ။
OpenID Connect (OIDC) သည် OAuth ပေါ်တွင် တည်ဆောက်ထားသော အထောက်အထားစိစစ်မှုအလွှာဖြစ်သည်။

> [!IMPORTANT]
> ဤနောက်ဆက်တွဲသည် ဖြန့်ချိမှုဒီဇိုင်း စစ်ဆေးရန်စာရင်းဖြစ်ပြီး စမ်းသပ်ပြီးသား Azure
> ဖြန့်ချိမှု လမ်းညွှန်မဟုတ်ပါ။ မပြောင်းလဲထားသော local demo သည်
> အများပြည်သူအသုံးပြုနိုင်သော ingress အတွက် အသင့်မဖြစ်သေးပါ။ ဒေသတွင်းစမ်းသပ်မှုများတွင် Container App၊ APIM policy၊ ပြင်ပ identity
> provider သို့မဟုတ် cloud credentials များကို အသုံးပြုပြီး စမ်းသပ်ထားခြင်းမရှိပါ။

## သင်လေ့လာရမည့်အရာများ

- အများပြည်သူသုံး MCP resource နှင့် authorization-server issuer ကို သတ်မှတ်ဖော်ထုတ်ပါ။
- Gateway နှင့် backend တို့တွင် လိုအပ်သော စစ်ဆေးမှုများကို ဖော်ပြပါ။
- ဖြန့်ချိမှုတစ်ခုကို production-ready ဟု မသတ်မှတ်မီ လက်ခံစမ်းသပ်မှုများကို စီစဉ်ပါ။

## ပစ်မှတ်ဗားရှင်းများနှင့် စမ်းသပ်ထားသော source

| အစိတ်အပိုင်း | ပစ်မှတ် |
|---|---|
| MCP specification | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | ကြည့်ရန် [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector အတွက် Node.js | 26.14.0 |

ဦးစွာ [local setup နှင့် Inspector လမ်းညွှန်ချက်များ](README.md)ကို စတင်ကြည့်ပါ။ အမှန်တကယ်
အကောင်အထည်ဖော်ထားသည့်ပုံစံသည် ဒုတိယ configuration ဥပမာထက် ပိုမိုကိုးကားသင့်သော အရင်းအမြစ်ဖြစ်သည်-

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) သည် အောက်ပါတို့ကို မှတ်ပုံတင်ပေးသည်-
  greeting tool နှင့် loopback Host/နှင့် Origin ခွင့်ပြုစာရင်းများ။
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  သည် authorization-server နှင့် resource-server filter များကို သီးခြားခွဲထားပြီး
  ကာကွယ်ထားသော resource metadata ကို ထုတ်ပြန်ကာ issuer၊ resource audience နှင့် scope တို့ကို စစ်ဆေးအတည်ပြုသည်။
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) သည် အောက်ပါတို့ကို သတ်မှတ်ပေးသည်-
  local issuer၊ resource နှင့် port။
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  သည် local token ထုတ်ပေးမှု၊ metadata၊ အထောက်အထားစစ်ဆေးပြီးသော MCP ခေါ်ဆိုမှုများနှင့်
  transport ပယ်ချမှုအခြေအနေများကို စမ်းသပ်သည်။
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  သည် client configuration ကို စစ်ဆေးပြီး မမှန်ကန်သော JWT issuer နှင့် audience များကို ပယ်ချသည်။

ဤစမ်းသပ်မှုများက gateway သည် တူညီသော အပြုအမူကို ထိန်းသိမ်းထားကြောင်း မသက်သေပြနိုင်ပါ။
ဤလေ့ကျင့်ခန်းတွင် ဖြန့်ချိအသုံးပြုနိုင်သော APIM policy မပါဝင်ပါ။

## အများပြည်သူသုံး resource နှင့် issuer ကို ရွေးချယ်ပါ

အဆိုပါ **issuer** သည် token များကို လက်မှတ်ထိုးပေးသော authorization server ကို သတ်မှတ်ဖော်ပြသည်။
အဆိုပါ **resource audience** သည် token တစ်ခုက ဝင်ရောက်ခွင့်ရှိသော API ကို သတ်မှတ်ဖော်ပြသည်။ Client ID
သည် ခေါ်ဆိုနေသော application ကို သတ်မှတ်ဖော်ပြသည်။ ၎င်းသည် MCP resource audience မဟုတ်ပါ။

ဥပမာအားဖြင့် အောက်ပါတို့သည် ဒီဇိုင်းအတွက် နမူနာများသာဖြစ်ပြီး ဖြန့်ချိထားသော endpoint များ မဟုတ်ပါ-

| သတ်မှတ်ချက် | ဥပမာ | သဘောတူညီထားရန် လိုအပ်ချက် |
|---|---|---|
| အများပြည်သူသုံး MCP resource | `https://mcp.example.com/mcp` | Client ၏ `resource` parameter၊ JWT audience၊ APIM audience စစ်ဆေးမှုနှင့် backend audience စစ်ဆေးမှု |
| Authorization-server issuer | `https://login.example.com/tenant` | Provider metadata၊ JWT issuer၊ APIM ယုံကြည်မှုနှင့် backend ယုံကြည်မှု |
| လိုအပ်သော ခွင့်ပြုချက် | `mcp.access` | Token permissions နှင့် gateway နှင့်/backend နှစ်ခုလုံး၏ ခွင့်ပြုချက်စည်းမျဉ်းများ |
| ကာကွယ်ထားသော resource metadata | MCP challenge တွင် ကြေညာထားသော အများပြည်သူသုံး HTTPS URL | Metadata ၏ `resource` သည် အများပြည်သူသုံး MCP resource ဖြစ်ပြီး၊ `authorization_servers` သည် ယုံကြည်စိတ်ချရသော issuer ကို သတ်မှတ်ဖော်ပြသည် |

APIM သည် အခြား private backend hostname တစ်ခုသို့ ချိတ်ဆက်နေသော်လည်း audience အဖြစ် အများပြည်သူသုံး MCP resource URI ကို အသုံးပြုပါ။
ဤတန်ဖိုးများကို ကိုက်ညီအောင်ထားပြီး
client ID သို့မဟုတ် မသက်ဆိုင်သော API တစ်ခု၏ token ကို လက်ခံရန် validation ကို အားလျော့မထားပါနှင့်။

ဤနမူနာသည် local client-credentials grant၊ မှတ်ဉာဏ်အတွင်းရှိ client registry
နှင့် startup အချိန်တွင် ထုတ်ပေးသော signing key များကို အသုံးပြုသည်။ `DEMO_OAUTH_ISSUER` သို့မဟုတ်
`DEMO_OAUTH_RESOURCE` ကို ပြောင်းလဲခြင်းသည် demo လိပ်စာများကိုသာ ပြောင်းလဲစေပြီး ပြင်ပ
identity provider နှင့် ချိတ်ဆက်ပေးခြင်း၊ key များကို အမြဲတမ်းသိမ်းဆည်းခြင်း သို့မဟုတ် production ယုံကြည်မှုကို ပြင်ဆင်ပေးခြင်း မဟုတ်ပါ။

Production အတွက် သီးသန့် authorization-server
ပေါင်းစည်းမှုကို အကောင်အထည်ဖော်ပြီး စစ်ဆေးအတည်ပြုပါ။ ဖြန့်ချိခြင်းမပြုမီ key rotation နှင့် credential စီမံခန့်ခွဲမှုကို အမြဲတမ်းသိမ်းဆည်းနိုင်ရန် ပြင်ဆင်ပါ။
အပြန်အလှန်လုပ်ဆောင်သော client များအတွက် PKCE ပါဝင်သည့် OAuth 2.1 authorization code၊
authorization-response issuer စစ်ဆေးအတည်ပြုမှုနှင့် လက်ရှိ client-registration
လိုအပ်ချက်များကို အသုံးပြုပြီး၊ အသုံးမပြုတော့သော DCR ထက် CIMD ကို ဦးစားပေးပါ။ Local machine-to-machine
demo သည် အဆိုပါ အပြန်အလှန်လုပ်ဆောင်မှုများကို အကောင်အထည်မဖော်ထားပါ။
[လက်ရှိ MCP authorization လိုအပ်ချက်များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Container App နယ်နိမိတ်ကို ပြင်ဆင်ပါ

ဤစိတ်ကြိုက် Java server အတွက် သီးခြား container app ကို အသုံးပြုပါ။ Container
တစ်ခုကို လက်ခံအသုံးပြုခြင်းဖြင့် MCP authorization ကို အလိုအလျောက် ထည့်သွင်းခြင်း သို့မဟုတ် အဆင့်မြှင့်ခြင်း မရှိပါ။

1. ပရောဂျက်ကို ဒေသတွင်းတွင် တည်ဆောက်ပြီး စစ်ဆေးရန် [README](README.md)ကို လိုက်နာပါ၊ ထို့နောက်
   Dockerfile ကို [Docker အသုံးပြုနိုင်သော ပတ်ဝန်းကျင်တွင် တည်ဆောက်ပါ။ ကွန်တိန်နာ](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) ကို
   အသုံးပြုခြင်းကို local Maven စမ်းသပ်မှုများတွင် အကျုံးမဝင်ပါ။
2. ဤနမူနာနှင့် ကိုက်ညီသော ingress ပစ်မှတ် port **8081**, ကို စီစဉ်ပါ။ ၎င်း၏ မူလ
   `SERVER_ADDRESS=127.0.0.1` ကို container port forwarding မှတစ်ဆင့် ဆက်သွယ်၍မရပါ။
   ကွန်တိန်နာအတွင်းတွင် bind လုပ်ရန် `SERVER_ADDRESS=0.0.0.0` လိုအပ်သည်။ ၎င်းသည်
   ingress အတွက် လိုအပ်သော်လည်း application ကို အများပြည်သူအသုံးပြုရန် အသင့်ဖြစ်စေခြင်း မရှိပါ။
3. SDK header validator ကို ဆက်လက်အသုံးပြုပါ။ ၎င်း၏ local-only ခွင့်ပြုစာရင်းများကို
   စိစစ်ပြီး အတည်ပြုထားသော backend/နှင့် ရွေးချယ်ထားသော topology အတွက် ခွင့်ပြုထားသော browser Origin များရှိသည့် gateway Host တန်ဖိုးများဖြင့် အစားထိုးပါ။
   Validation ကို မဖယ်ရှားပါနှင့်၊ လမ်းကြောင်းအလုပ်လုပ်စေရန် ကန့်သတ်မထားသော
   wildcard များကိုလည်း အသုံးမပြုပါနှင့်။ သင်ထိန်းချုပ်သော gateway မှလာသော forwarded header များကိုသာ ယုံကြည်ပါ။
   ။
4. APIM မှ ဝင်ရောက်နိုင်သော private backend ကို ဦးစားပေးပါ၊ သို့မဟုတ် backend ingress ကို
   ရည်ရွယ်ထားသော gateway network အတွက်သာ ကန့်သတ်ပါ။ Gateway configuration လွယ်ကူစေရန်အတွက်သာ Container App ကို
   အများပြည်သူထံ ဝင်ရောက်နိုင်အောင် မလုပ်ပါနှင့်။
5. အများပြည်သူသုံး နယ်နိမိတ်တွင် HTTPS ကို မဖြစ်မနေသုံးစေပြီး backend TLS certificate များကို စစ်ဆေးအတည်ပြုပါ။
   Credential များကို image layer၊
   command သို့မဟုတ် source file များတွင် မထားဘဲ managed secret သို့မဟုတ် Key Vault တွင် သိမ်းဆည်းပါ။
6. Replica များ ထပ်မထည့်မီ key အမြဲတမ်းသိမ်းဆည်းမှုနှင့် provider ပေါင်းစည်းမှုကို ဖြေရှင်းပါ။
   မပြောင်းလဲထားသော demo ၏ process တစ်ခုချင်းစီသုံး signing key များသည် မျှဝေသုံးစွဲသည့် identity
   service မဟုတ်သလို ပြန်လည်စတင်သည့်အခါလည်း ပြောင်းလဲသွားသည်။

ပံ့ပိုးပေးထားသော hosting နှင့် ingress ရွေးချယ်စရာများအတွက် ကြည့်ရန်
[Container Apps ပေါ်ရှိ MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
နှင့် [Container Apps ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## APIM နယ်နိမိတ်ကို ပြင်ဆင်ပါ

ရှိပြီးသား MCP HTTP endpoint ကို ကာကွယ်၍ လမ်းကြောင်းသတ်မှတ်ရန် APIM ကို အသုံးပြုပါ။
managed MCP feature တစ်ခုကို ဖွင့်ခြင်းဖြင့် backend protocol ကို အဆင့်မြှင့်ပေးမည်ဟု မယူဆပါနှင့်။

**နယ်နိမိတ်နှစ်ခုလုံးတွင် စစ်ဆေးအတည်ပြုပါ.** သင့်တော်သော token-validation
policy တစ်ခုကို ပြင်ဆင်ပြီး tool request များကို လမ်းကြောင်းသတ်မှတ်မပေးမီ ယုံကြည်စိတ်ချရသော လက်မှတ်၊ issuer၊ သက်တမ်းကုန်ချိန်၊ အများပြည်သူသုံး MCP audience
နှင့် လိုအပ်သော permission တို့ကို စစ်ဆေးပါ။ Provider ၏
အမှန်တကယ် scope သို့မဟုတ် application-permission claim ပုံစံနှင့် ကိုက်ညီစေပါ။ APIM က request တစ်ခုတည်းကို စစ်ဆေးပြီးသော်လည်း backend JWT နှင့်
permission စစ်ဆေးမှုကို ဖွင့်ထားပါ။

APIM ၏ `validate-jwt` policy သည် provider ၏ OpenID Connect discovery
document ကို အသုံးပြု၍ signing key များကို ရှာဖွေနိုင်သည်။ အသုံးပြုနေသော provider က ပံ့ပိုးပေးသည့် metadata
နှင့် key-rotation configuration ကို အသုံးပြုပါ။ ဤ demo တွင် OIDC discovery ကို ဖွင့်မထားပါ-
ရှိသည်ဟု `/.well-known/openid-configuration` ရှိမည်ဟု မယူဆပါနှင့်၊ ထို့အပြင်
authorization-server discovery ကို MCP protected-resource metadata နှင့် မရောထွေးပါနှင့်။

**Discovery ကို ဆက်လက်ဝင်ရောက်နိုင်အောင်ထားပါ.** access token
လိုအပ်ခြင်းမရှိဘဲ protected-resource metadata သို့ လမ်းကြောင်းပို့ပါ။ Client များရယူရန် ကြိုးစားနေသော access token
`WWW-Authenticate` ကို 401 `resource_metadata` challenge နှင့် ၎င်း၏ URL ကို ထိန်းသိမ်းပါ။ Challenge
နှင့် metadata တွင် loopback သို့မဟုတ် private container လိပ်စာများမဟုတ်ဘဲ အများပြည်သူရောက်ရှိနိုင်သော HTTPS URL များ ပါဝင်ရမည်။
Request သည် backend ထံ မရောက်မီ APIM က ပယ်ချလိုက်ပါက
APIM ၏ ကိုယ်ပိုင် 401 တုံ့ပြန်ချက်တွင် သင့်လျော်သော metadata challenge ပါဝင်ရမည်။
Authorization-server discovery နှင့် token endpoint များကို MCP tool
လမ်းကြောင်း၏ access-token လိုအပ်ချက်မှ သီးခြားထားပါ။ Token endpoint တွင်မူ
provider ၏ client authentication လိုအပ်ချက် ရှိနေဆဲဖြစ်သည်။

ပေါင်းစပ်ထားသော local demo သည် authorization server
နှင့် MCP resource တို့၏ origin တစ်ခုတည်းဖြစ်သောကြောင့် ၎င်း၏ metadata challenge ကို local issuer မှ တည်ဆောက်သည်။
Authorization server ကို MCP resource နှင့် ခွဲထားရန် ထို logic ကို ပြုပြင်ပြီး gateway မှတစ်ဆင့် စမ်းသပ်ရန်
လိုအပ်သည်။ လိပ်စာဆိုင်ရာ property များကိုသာ ပြောင်းလဲခြင်းဖြင့် မလုံလောက်ပါ။

**Protocol ကို မပျက်မကွက် ထိန်းသိမ်းပါ.** POST ကို ပေးပို့ပါ `/mcp`နှင့်
တစ်ကြိမ်စီအတွက် `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`အပါအဝင် JSON body၊ ထို့အပြင်
လိုအပ်သော content-negotiation header များကို ထိန်းသိမ်းပါ။ JSON-RPC error များနှင့် streaming
POST တုံ့ပြန်ချက်များကို login HTML ဖြင့် အစားထိုးခြင်း၊ ပြီးဆုံးသည်အထိ progress ကို ကြားခံသိမ်းဆည်းခြင်း၊
သို့မဟုတ် မသင့်လျော်သော timeout သတ်မှတ်ခြင်းမရှိဘဲ ထိန်းသိမ်းပါ။ Startup handshake၊
session header သို့မဟုတ် ပြန်လည်စတင်နိုင်သော GET transport ကို မထည့်ပါနှင့်။ အထောက်အထားစစ်ဆေးထားသော MCP ရလဒ်များကို ခေါ်ဆိုသူများအကြား မျှဝေ၍ cache မလုပ်ပါနှင့်။
။

**မသက်ဆိုင်သော token များကို ဆက်လက်ပေးပို့ခြင်း မပြုပါနှင့်.** MCP resource တစ်ခုအတွက် ရည်ရွယ်ထားသော bearer
token တစ်ခုတည်းကို APIM မှတစ်ဆင့် ၎င်း၏ကိုယ်ပိုင် MCP backend သို့ ပေးပို့နိုင်ပြီး၊ ထိုနေရာတွင် ထပ်မံစစ်ဆေးအတည်ပြုမည်။
ဤသည်မှာ ယုတ္တိအရ resource တစ်ခုတည်းအတွက် gateway မှတစ်ဆင့် ပေးပို့ခြင်းဖြစ်ပြီး၊
အခြား API အတွက် ထုတ်ပေးထားသော token ကို လက်ခံရန် သို့မဟုတ် downstream service တစ်ခုထံ ပြန်လည်ပေးပို့ရန် ခွင့်ပြုချက်မဟုတ်ပါ။
Downstream ခေါ်ဆိုမှုများအတွက် သီးခြားခွင့်ပြုထားပြီး သင့်တော်သောပစ်မှတ်သို့ သတ်မှတ်ထားသည့် credential များကို ရယူပါ။
Token တစ်ခုကို လက်ခံစေရန် backend validation ကို မည်သည့်အခါမျှ ပိတ်မထားပါနှင့်၊
audience စစ်ဆေးမှုများကိုလည်း အစားမထိုးပါနှင့်။

ကြည့်ရန် [APIM တွင် MCP ဝင်ရောက်ခွင့်ကို လုံခြုံစေခြင်း](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
နှင့် [validate-jwt policy အကိုးအကား](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## ဖြန့်ချိမှုလက်ခံစစ်ဆေးရန်စာရင်း

အများပြည်သူသုံး gateway ကို အသုံးပြု၍ ဤစစ်ဆေးမှုများကို လုပ်ဆောင်ပါ။ ဖြန့်ချိမှု အလုပ်လုပ်နေသည်ဟု မဖော်ပြမီ အမှန်တကယ်သုံးခဲ့သော command
များနှင့် ရလဒ်များကို မှတ်တမ်းတင်ပါ-

- Token မပါလျှင် 401 ပြန်ပေးပြီး ရောက်ရှိနိုင်သော protected-resource metadata
  challenge ပါရမည်။ Metadata တွင် အများပြည်သူသုံး resource နှင့် ယုံကြည်စိတ်ချရသော issuer ကို သတ်မှတ်ဖော်ပြရမည်။
- မှားယွင်းသော issuer၊ audience၊ permission၊ သက်တမ်းကုန်သော token နှင့် မမှန်ကန်သော လက်မှတ်များကို
  APIM နှင့် backend နှစ်ခုစလုံးက ပယ်ချရမည်။ စစ်ဆေးမှုများကို ကျော်လွှားနိုင်သော အခြားလမ်းကြောင်း မရှိရပါ။
- ခွင့်ပြုချက်ရရှိပြီး လက်ရှိ protocol ကို အသုံးပြုသော client တစ်ခုသည် server ကို ရှာဖွေတွေ့ရှိကာ စာရင်းကြည့်ပြီး
  `hello`ကို ခေါ်ဆိုနိုင်ကာ APIM မှတစ်ဆင့် မျှော်မှန်းထားသော နှုတ်ဆက်စာကို လက်ခံရရှိရမည်။
- တိုက်ရိုက် response များတွင် `resultType`ကို ထိန်းသိမ်းထားရမည်။ မပံ့ပိုးသော version များကို ပယ်ချရမည်။
  Origin/နှင့် Host ကာကွယ်မှုများ၊ POST သာလက်ခံသည့် အပြုအမူတို့ ဆက်လက်ထိရောက်နေရမည်။
- အသုံးပြုသည့်နေရာတွင် streaming သည် progress နှင့် ပြီးဆုံးမှုကို ထိန်းသိမ်းရမည်။ Gateway caching၊
  CORS၊ error policy နှင့် timeout များသည် MCP စာချုပ်ကို မပြောင်းလဲစေရပါ။
- ပြန်လည်စတင်ခြင်း၊ signing-key rotation နှင့် replica စမ်းသပ်မှုများသည် ရည်ရွယ်ထားသော
  ခွင့်ပြုချက်အပြုအမူကို ထိန်းသိမ်းပြီး log များတွင် token များ မပေါ်စေရပါ။

Local Java နှင့် Inspector ရလဒ်များသည် local နမူနာအတွက်သာ သက်ဆိုင်ပြီး၊ ၎င်းတို့က
Azure ဖြန့်ချိမှု၏ အပြုအမူကို သက်သေမပြပါ။ Azure resource များ၊ လမ်းကြောင်းချိတ်ဆက်မှု၊ policy များ၊
provider ယုံကြည်မှုနှင့် ဖြန့်ချိမှုကုန်ကျစရိတ်များကို သင့်ကိုယ်ပိုင်ပြင်ဆင်ထားသော ဖြန့်ချိမှုတွင် စစ်ဆေးအတည်ပြုပါ။

## စစ်ဆေးပြီး နောက်တစ်ဆင့်

Gateway တစ်ခုက token ကို စစ်ဆေးအတည်ပြုပါက backend သည် ၎င်း၏ audience နှင့်
permission စစ်ဆေးမှုများကို ကျော်လွှားနိုင်ပါသလား။ မရပါ။ နယ်နိမိတ်နှစ်ခုလုံးတွင် ခွင့်ပြုချက်ကို စစ်ဆေးအတည်ပြုပါ။
ဤနောက်ဆက်တွဲသည် ဒီဇိုင်းလေ့ကျင့်ခန်းသာဖြစ်ပြီး ဖြန့်ချိမှုလမ်းညွှန်မဟုတ်ပါ။ နောက်ထပ် Stage 5 ခေါင်းစဉ်တစ်ခုကို ရွေးချယ်ရန်
[အဆင့်မြင့်ခေါင်းစဉ်များ အညွှန်း](../README.md) သို့ ပြန်သွားပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->