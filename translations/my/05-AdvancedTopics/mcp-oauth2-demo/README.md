# OAuth ကာကွယ်မှုပါသော MCP နှုတ်ဆက်စာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS ကို အသုံးပြုပါ (Temurin 25.0.5.1+2), Maven 3.9.16၊ Spring AI 2.1.0၊
နှင့် MCP Java SDK 2.2.0 ကို အသုံးပြုပါ။ Spring Boot ဗားရှင်းကို [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**အဆင့် ၃ · အလယ်အလတ် · ခန့်မှန်းခြေ ၆၀–၁၂၀ မိနစ်**, တပ်ဆင်ချိန်၊
ဒေါင်းလုဒ်များနှင့် cloud စတင်သတ်မှတ်ချိန်တို့ မပါဝင်ပါ။ ဦးစွာ [Module 02 security](../../02-Security/README.md)
နှင့် [ရိုးရှင်းသော အထောက်အထားစိစစ်ခြင်း](../../03-GettingStarted/11-simple-auth/README.md).

OAuth သည် client တစ်ခုအား ကာကွယ်ထားသော ရင်းမြစ်တစ်ခုအတွက် access token ရယူစေသည်။ ဤနေရာတွင်
ရင်းမြစ်မှာ MCP endpoint ဖြစ်ပြီး token ၏ audience က ထို
endpoint ကို သတ်မှတ်သည်။ ဤဥပမာသည် မိမိကိုယ်စား လုပ်ဆောင်သော ပရိုဂရမ်အတွက် client-credentials grant ကို အသုံးပြုထားသည်။
အသုံးပြုသူတစ်ဦး ဝင်ရောက်ခြင်းကို သရုပ်ပြထားခြင်း မဟုတ်ပါ။
Access token သည် JSON Web Token (JWT)ဖြစ်သည်။ ၎င်းသည် အောက်ပါတို့အပါအဝင် claims များကို လက်မှတ်ရေးထိုးထားသော စုစည်းမှုတစ်ခုဖြစ်သည်-
၎င်း၏ issuer၊ ရည်ရွယ်ထားသော audience နှင့် ခွင့်ပြုချက်များ။ Scope သည် client က
တောင်းဆိုထားသော ခွင့်ပြုချက်ကို အမည်ပေးသည်။

Token **ထုတ်ပေးသူ** သည် token ကို ထုတ်ပေးသော authorization server ဖြစ်သည်။
**Bearer token** ကို client က ရည်ရွယ်ထားသော ရင်းမြစ်ကို ဝင်ရောက်ရန် တင်ပြသည်။
ထို့ကြောင့် ၎င်းကို လျှို့ဝှက်ထားပါ။ ကာကွယ်ထားသော ရင်းမြစ်၏ metadata က မည်သည့်
ရင်းမြစ်ကို ကာကွယ်ထားကြောင်းနှင့် ၎င်း၏ authorization server ကို မည်သည့်နေရာတွင် ရှာဖွေရမည်ကို client အား ပြောပြသည်။

> [!WARNING]
> ဤသည် ဒေသတွင်း စက်အချင်းချင်း သင်ယူရန် နမူနာဖြစ်ပြီး ထုတ်လုပ်ရေးအတွက် အထောက်အထားစိစစ်ပေးသူ မဟုတ်ပါ။
> Clients နှင့် tokens များကို memory ထဲတွင် သိမ်းဆည်းထားပြီး လက်မှတ်ရေးထိုးသော key များသည် စတင်ချိန်တိုင်း ပြောင်းလဲသည်။
> မျှဝေသုံးစွဲသော သို့မဟုတ် source ထိန်းချုပ်မှုအောက်တွင် ရှိသော client secret ကို ဘယ်တော့မှ ဖြန့်ချိအသုံးမပြုပါနှင့်။

## သင်လေ့လာရမည့်အရာများ

- OAuth client credentials grant ဖြင့် access token ထုတ်ပေးခြင်း။
- RFC 9728 ကို အသုံးပြု၍ ကာကွယ်ထားသော ရင်းမြစ် metadata ကို ရှာဖွေခြင်း။
- RFC 8707 ၏ `resource` parameter ကို အသုံးပြုပြီး MCP ရင်းမြစ်အတွက် token တောင်းဆိုခြင်း။
- MCP တောင်းဆိုမှုများတွင် JWT ၏ issuer၊ audience နှင့် `mcp.access` scope ကို စစ်ဆေးအတည်ပြုခြင်း။
- တရားဝင် SDK နှင့် bearer authentication ကို အသုံးပြု၍ အမှန်တကယ် MCP tool တစ်ခုကို ခေါ်ဆိုခြင်း။

ဤ `hello` MCP tool ကို `/mcp`တွင် ရရှိနိုင်သည်။ session သို့မဟုတ် စတင်ချိန် handshake မရှိပါ။
SDK သည် တောင်းဆိုမှုတစ်ခုချင်းစီအတွက် metadata နှင့် HTTP header များကို ပံ့ပိုးပေးသည်။

## တပ်ဆင်သတ်မှတ်ခြင်း

PowerShell ကို `05-AdvancedTopics\mcp-oauth2-demo`တွင် ဖွင့်ပါ။
`OAUTH_CLIENT_SECRET` ကို ထူးခြားသော ဒေသတွင်းတန်ဖိုးတစ်ခုအဖြစ် သတ်မှတ်ပြီး source
ဖိုင်များနှင့် shell history ထဲတွင် မထားပါနှင့်။ Prompt တွင် တန်ဖိုးကို ရိုက်ထည့်ပါ-

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` သည် ဆက်တင်များကို စာရင်းပြုစုသည်။
Spring Boot သည် `.env` ဖိုင်များကို အလိုအလျောက် မဖွင့်ပါ။

```powershell
mvn clean verify
```

စမ်းသပ်မှုများသည် ယာယီအသုံးပြုမည့် ဒေသတွင်း secret တစ်ခုကို ပေးသွင်းပြီး၊ ကျပန်း ဒေသတွင်း port တစ်ခုကို စတင်ကာ၊ token ရယူပြီး၊ နှုတ်ဆက်စကား tool ကို ရှာဖွေခေါ်ဆိုရန် တရားဝင် SDK ကို အသုံးပြုသည်။
စမ်းသပ်မှုများသည် ယာယီအသုံးပြုမည့် ဒေသတွင်း secret တစ်ခုကို ပေးသွင်းပြီး၊ ကျပန်း ဒေသတွင်း port တစ်ခုကို စတင်ကာ၊ token ရယူပြီး၊ နှုတ်ဆက်စကား tool ကို ရှာဖွေခေါ်ဆိုရန် တရားဝင် SDK ကို အသုံးပြုသည်။
Azure အထောက်အထားများ သို့မဟုတ် ပြင်ပ authorization provider များကို အသုံးမပြုပါ။
Build ပြီးဆုံးသောအခါ `BUILD SUCCESS`ဖြင့် အဆုံးသတ်သင့်သည်။ Maven သို့မဟုတ် Java ကို ရှာမတွေ့ပါက၊
အထက်တွင် ဖော်ပြထားသော ဗားရှင်းများကို ထည့်သွင်းပြီး terminal ကို ပြန်ဖွင့်ပါ။ Build မအောင်မြင်ပါက
server command ကို ဆက်မလုပ်မီ ပထမဆုံး Maven error ကို ဖတ်ပါ။

## ဒေသတွင်းတွင် လုပ်ဆောင်ခြင်း

ဤလမ်းညွှန်မှ `OAUTH_CLIENT_SECRET` ကို သတ်မှတ်ထားပြီး:

```powershell
mvn spring-boot:run
```

Service သည် `127.0.0.1:8081`တွင် bind လုပ်သည်။ MCP transport သည် loopback
Host နှင့် Origin header များကိုသာ ခွင့်ပြုသည်။ Bearer token မပါလျှင် 401 ကို ပြန်ပေးပြီး
`WWW-Authenticate` ကာကွယ်ထားသော ရင်းမြစ် metadata သို့ ညွှန်ပြသည့် challenge ပါဝင်သည်-

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

အခြား PowerShell terminal တစ်ခုတွင် တူညီသော ဒေသတွင်း `OAUTH_CLIENT_SECRET`,
ကို သတ်မှတ်ပြီး token ကို ဖိုင်ထဲသို့ မရေးဘဲ တောင်းဆိုပါ-

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Authorization server သည် resource indicator မပါရှိခြင်း သို့မဟုတ် ကွဲပြားခြင်းကို ပယ်ချသည်။
Resource server သည် ဤ demo ၏ key ဖြင့် လက်မှတ်ရေးထိုးထားပြီး၊
သတ်မှတ်ထားသော issuer၊ MCP ရင်းမြစ်ကို audience အဖြစ် သတ်မှတ်ထားမှုနှင့် လိုအပ်သော scope ပါရှိသည့် JWT များကိုသာ လက်ခံသည်။

`OAuthMcpProtocolTest.java` သည် တရားဝင် SDK ၏ တောင်းဆိုမှုတိုင်းတွင် token ကို တွဲပေးပုံကို
သရုပ်ပြသည်-

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

ကို ခေါ်ဆိုပြီး၊ `client.discover()`, `client.tools().list()`ထို့နောက်
`client.tool("hello").arguments(Map.of()).call()`ကို ခေါ်ဆိုပါ။ နှုတ်ဆက်စကားသည်
`Hello from MCP OAuth2 Demo!`ဖြစ်ပြီး၊ tool ရလဒ်တွင် `resultType: "complete"`.
Resources နှင့် prompts များ ဗလာဖြစ်သည်။

memory ထဲရှိ တူညီသော `$token`ကို အသုံးပြု၍ Inspector မှတစ်ဆင့် နှုတ်ဆက်စကားကို စစ်ဆေးပါ-
ဤရွေးချယ်နိုင်သော အဆင့်အတွက် Node.js **26.14.0** နှင့် သတ်မှတ်ထားသော
Inspector package ကို ရယူရန် network အသုံးပြုခွင့် လိုအပ်သည်။

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

protocol ခေတ်ကာလကို အတိအလင်း သတ်မှတ်ပြီး token ကို ဖိုင်များနှင့် source
ထိန်းချုပ်မှုထဲတွင် မထားပါနှင့်။ `--stored-auth-only` သည် မမျှော်လင့်ထားသော အပြန်အလှန်ဝင်ရောက်မှုကို တားဆီးသည်။ ဤ
command သည် browser OAuth ကို သုံးမည့်အစား bearer token ကို တိုက်ရိုက်ပေးသွင်းသည်။
မျှော်လင့်ထားရမည့် ရလဒ်မှာ `Hello from MCP OAuth2 Demo!` ဖြစ်သည်၊ tool ရလဒ် ပြီးစီးသွားသောအခါ။
401 ရပါက server လည်ပတ်နေခြင်းရှိမရှိ၊ terminal နှစ်ခုလုံးတွင် တူညီသော secret ကို သုံးထားခြင်းရှိမရှိ၊
နှင့် token ကို `http://127.0.0.1:8081/mcp`အတွက် တောင်းဆိုထားခြင်းရှိမရှိ စစ်ဆေးပါ။ ပြီးဆုံးပါက server ကို
Ctrl+C ဖြင့် ရပ်ပါ။

## သင်နားလည်မှုကို စစ်ဆေးပါ

အခြား API အတွက် access token တစ်ခုကို ဤနေရာတွင် အဘယ်ကြောင့် အသုံးမပြုနိုင်သနည်း။ Server သည် token ၏ audience ကို ၎င်း၏ကိုယ်ပိုင်
MCP ရင်းမြစ်နှင့် တိုက်စစ်သည်။ ဒေသတွင်းနမူနာသည် ထိုနယ်နိမိတ်ကို
စစ်ဆေးအတည်ပြုသည်။ သို့သော် ထုတ်လုပ်ရေးအတွက် identity service တစ်ခုကို တည်ဆောက်ပေးခြင်း မဟုတ်ပါ။

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Container သည် Java 25 ကို အသုံးပြုသည်။ ထုတ်ဝေထားသော host port သည် loopback သီးသန့်အဖြစ် ရှိနေသည်။
Container လုပ်ဆောင်မှုသည် Maven စမ်းသပ်မှုများနှင့် သီးခြားဖြစ်သည်။ ၎င်းကို terminal
တွင် `OAUTH_CLIENT_SECRET` ဆက်လက်သတ်မှတ်ထားသည့်အချိန်တွင် လုပ်ဆောင်ပြီး Ctrl+C ဖြင့် ရပ်ပါ။

ဒေသတွင်း သို့မဟုတ် ရွေးချယ်နိုင်သော container လေ့ကျင့်ခန်း ပြီးနောက်၊ PowerShell terminal တစ်ခုစီတွင် variable များနှင့်
environment ဆက်တင်ကို ရှင်းလင်းပါ-

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## ထုတ်လုပ်ရေးနှင့် အပြန်အလှန်ဝင်ရောက်မှု

အပြန်အလှန်အသုံးပြုသော client များအတွက် ပြင်ပ OAuth 2.1 authorization server ကို အသုံးပြုပြီး၊
authorization code နှင့် PKCE၊ issuer စစ်ဆေးမှုများ၊ တည်မြဲသော key များ၊ သက်တမ်းတိုသော
resource-bound token များနှင့် စီမံခန့်ခွဲထားသော အထောက်အထားများကို အသုံးပြုပါ။ ဤနမူနာ၏ client
credentials grant သည် browser sign-in၊ PKCE၊ CIMD သို့မဟုတ် DCR ကို အကောင်အထည်မဖော်ပါ။
Dynamic Client Registration (DCR) သည် client တစ်ခုကို authorization
server တစ်ခုတွင် မှတ်ပုံတင်ပေးသည်။ ဤ demo သည် model-provider token များကို MCP server သို့ ဆက်လက်ပို့ဆောင်ခြင်း မပြုပါ။
PKCE သည် authorization code ကို ၎င်းကို တောင်းဆိုခဲ့သော client နှင့် ချိတ်ဆက်ပေးသည်။ ၎င်း၏ S256
နည်းလမ်းသည် SHA-256 hash function ကို အသုံးပြု၍ challenge တစ်ခုကို ဖန်တီးသည်။ CIMD
(Client ID Metadata Documents) သည် ထုတ်ဝေထားသော metadata မှတစ်ဆင့် client တစ်ခုကို ဖော်ပြသည်။
အသေးစိတ်ကို [Entra lesson](../mcp-security-entra/README.md) တွင် အပြန်အလှန်အသုံးပြုသော
လုပ်ဆောင်ပုံအကြောင်း ရှင်းပြထားသည်။

ဒေသတွင်းလိပ်စာကို ပြောင်းလဲပါက `DEMO_OAUTH_ISSUER` နှင့်
`DEMO_OAUTH_RESOURCE` ကို token တောင်းဆိုမှုနှင့် metadata တို့တွင် တသမတ်တည်း သတ်မှတ်ပြီး၊
HTTP ခွင့်ပြုစာရင်းများကို ပြန်လည်စစ်ဆေးပါ။ ဤ in-process authorization server ကို
ထုတ်လုပ်ရေးဝန်ဆောင်မှုအဖြစ် အများသုံးမထားပါနှင့်။ တိုက်ရိုက် Entra ID၊ ပြင်ပ provider၊ Azure ဖြန့်ချိမှု
နှင့် container လုပ်ဆောင်မှုများသည် အထောက်အထားလိုအပ်သည့် သီးခြားစစ်ဆေးအတည်ပြုမှုများအဖြစ် ရှိနေသည်။

လက်ရှိ [authorization လိုအပ်ချက်များကို ကြည့်ပါ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## နောက်တစ်ဆင့်

**ယခင်:** [ရိုးရှင်းသော အထောက်အထားစိစစ်ခြင်း](../../03-GettingStarted/11-simple-auth/README.md) ·
**နောက်တစ်ခု:** [Microsoft Entra ID နှင့် MCP authorization](../mcp-security-entra/README.md).
ရွေးချယ်နိုင်သော အဆင့်မြင့်ပြန်လည်လေ့လာမှုဖြစ်သည့် [Azure ဖြန့်ချိမှု ဒီဇိုင်း](./apimoauth.md) ကို ကြည့်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->