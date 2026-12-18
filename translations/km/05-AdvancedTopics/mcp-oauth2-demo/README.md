# សារស្វាគមន៍ MCP ដែលការពារដោយ OAuth

មេរៀននេះផ្តោតលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ប្រើ Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
និង MCP Java SDK 2.2.0។ ស្វែងរកកំណែ Spring Boot នៅក្នុង [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**ដំណាក់កាលទី 3 · កម្រិតមធ្យម · ប៉ាន់ស្មាន 60–120 នាទី**, មិនរាប់បញ្ចូលការរៀបចំ,
ការទាញយក និងការផ្តល់ធនធានលើ cloud។ សូមបញ្ចប់ជាមុននូវ [Module 02 សុវត្ថិភាព](../../02-Security/README.md)
និង [ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវសាមញ្ញ](../../03-GettingStarted/11-simple-auth/README.md).

OAuth អនុញ្ញាតឱ្យ client ទទួលបាន access token សម្រាប់ធនធានដែលត្រូវបានការពារ។ នៅទីនេះ
ធនធានគឺជា endpoint MCP ហើយ audience របស់ token កំណត់អត្តសញ្ញាណ
endpoint នោះ។ ឧទាហរណ៍នេះប្រើ grant ប្រភេទ client-credentials សម្រាប់កម្មវិធីដែលធ្វើសកម្មភាព
ក្នុងនាមខ្លួនឯង; វាមិនបង្ហាញពីការចូលប្រើរបស់អ្នកប្រើទេ។
access token គឺជា JSON Web Token (JWT): សំណុំនៃ claims ដែលបានចុះហត្ថលេខា រួមមាន
issuer, audience ដែលបានកំណត់គោលដៅ និងសិទ្ធិ។ scope កំណត់ឈ្មោះសិទ្ធិមួយ
ដែល client ស្នើសុំ។

ម៉ាស៊ីន **ចេញ token** គឺជា authorization server ដែលចេញ token។
**Bearer token** ត្រូវបាន client បង្ហាញ ដើម្បីចូលប្រើធនធានដែលកំណត់គោលដៅរបស់វា,
ដូច្នេះត្រូវរក្សាវាជាការសម្ងាត់។ ទិន្នន័យមេតារបស់ធនធានដែលបានការពារ ប្រាប់ client ថា
ធនធានណាត្រូវបានការពារ និងកន្លែងណាដែលអាចរក authorization server របស់វា។

> [!WARNING]
> នេះជាគំរូសិក្សាក្នុងម៉ាស៊ីនមូលដ្ឋានពីរវាងម៉ាស៊ីន មិនមែនជា identity provider សម្រាប់ផលិតកម្មទេ
> ។ Client និង token ត្រូវបានរក្សាទុកក្នុង memory ហើយសោចុះហត្ថលេខាប្រែប្រួល
> នៅពេលចាប់ផ្ដើម។ កុំដាក់ពង្រាយ client secret ដែលប្រើរួមគ្នា ឬរក្សាទុកក្នុង source code ជាដាច់ខាត។

## អ្វីដែលអ្នកនឹងរៀន

- ចេញ access token ដោយប្រើ OAuth client credentials grant។
- ស្វែងរកទិន្នន័យមេតារបស់ធនធានដែលបានការពារ ដោយប្រើ RFC 9728។
- ស្នើសុំ token សម្រាប់ធនធាន MCP ដោយប្រើ `resource` ប៉ារ៉ាម៉ែត្រ។
- ផ្ទៀងផ្ទាត់ issuer, audience និង `mcp.access` scope របស់ JWT លើសំណើ MCP។
- ហៅប្រើឧបករណ៍ MCP ពិត ដោយប្រើ SDK ផ្លូវការ និងការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវដោយ bearer។

ឧបករណ៍ `hello` MCP អាចប្រើបាននៅ `/mcp`។ មិនមាន session ឬការចាប់ដៃគ្នាពេលចាប់ផ្ដើមទេ
។ SDK ផ្ដល់ទិន្នន័យមេតា និង HTTP headers សម្រាប់សំណើនីមួយៗ។

## ការរៀបចំ

បើក PowerShell នៅក្នុង `05-AdvancedTopics\mcp-oauth2-demo`។ កំណត់
`OAUTH_CLIENT_SECRET` ឱ្យមានតម្លៃមូលដ្ឋានតែមួយគត់ ដោយកុំដាក់វាក្នុង source
files ឬប្រវត្តិ shell។ បញ្ចូលតម្លៃនៅពេលមានការស្នើសុំ៖

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` បង្ហាញការកំណត់;
Spring Boot មិនផ្ទុក `.env` files. ដោយស្វ័យប្រវត្តិទេ

```powershell
mvn clean verify
```

តេស្តផ្ដល់ secret មូលដ្ឋានបណ្ដោះអាសន្ន ចាប់ផ្ដើម port មូលដ្ឋានចៃដន្យ ទទួលបាន
token ហើយប្រើ SDK ផ្លូវការដើម្បីស្វែងរក និងហៅឧបករណ៍ស្វាគមន៍។
មិនប្រើ Azure credentials ឬអ្នកផ្ដល់សេវាផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវខាងក្រៅទេ។
ការបង្កើតគួរតែបញ្ចប់ដោយ `BUILD SUCCESS`។ ប្រសិនបើរកមិនឃើញ Maven ឬ Java,
សូមដំឡើងកំណែដែលបានរាយខាងលើ ហើយបើក terminal ឡើងវិញ; ប្រសិនបើការបង្កើតបរាជ័យ,
សូមអានកំហុស Maven ដំបូងបង្អស់ ជាជាងបន្តទៅពាក្យបញ្ជា server។

## ដំណើរការក្នុងម៉ាស៊ីនមូលដ្ឋាន

ពីថតនេះ ដោយកំណត់ `OAUTH_CLIENT_SECRET` រួចហើយ៖

```powershell
mvn spring-boot:run
```

សេវានេះភ្ជាប់ទៅ `127.0.0.1:8081`។ MCP transport អនុញ្ញាតតែ headers ប្រភេទ loopback
Host និង Origin ប៉ុណ្ណោះ។ បើគ្មាន bearer token វានឹងត្រឡប់ 401 ជាមួយនឹង
`WWW-Authenticate` challenge ដែលភ្ជាប់ទៅទិន្នន័យមេតារបស់ធនធានដែលបានការពារ៖

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

នៅក្នុង terminal PowerShell មួយទៀត សូមកំណត់ local ដូចគ្នា `OAUTH_CLIENT_SECRET`,
បន្ទាប់មកស្នើសុំ token ដោយមិនសរសេរវាទៅក្នុងឯកសារ៖

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

authorization server បដិសេធសំណើដែលខ្វះ resource indicator ឬមានតម្លៃខុស។
resource server ទទួលយកតែ JWT ដែលបានចុះហត្ថលេខាដោយសោរបស់គំរូនេះ និងមាន
issuer ដែលបានកំណត់ ធនធាន MCP ជា audience និង scope ដែលត្រូវការ។

`OAuthMcpProtocolTest.java` បង្ហាញពីការភ្ជាប់ token ទៅនឹងសំណើ SDK ផ្លូវការនីមួយៗ៖
៖

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

ហៅ `client.discover()`, `client.tools().list()`, បន្ទាប់មក
`client.tool("hello").arguments(Map.of()).call()`។ សារស្វាគមន៍គឺ
`Hello from MCP OAuth2 Demo!`; លទ្ធផលឧបករណ៍មាន `resultType: "complete"`.
Resources និង prompts ទទេ។

ដោយប្រើ `$token`ដដែលដែលរក្សាទុកក្នុង memory សូមពិនិត្យសារស្វាគមន៍តាមរយៈ Inspector៖
ជំហានជាជម្រើសនេះត្រូវការ Node.js **26.14.0** និងការចូលប្រើបណ្ដាញ ដើម្បីទទួលបាន
កញ្ចប់ Inspector ដែលបានបញ្ជាក់។

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

បញ្ជាក់សម័យ protocol ឱ្យច្បាស់ ហើយកុំដាក់ token ក្នុងឯកសារ ឬ source
control។ `--stored-auth-only` ការកំណត់នេះការពារការចូលប្រើអន្តរកម្មដែលមិនបានរំពឹងទុក; ពាក្យបញ្ជានេះ
ផ្ដល់ bearer token ដោយផ្ទាល់ ជំនួសឱ្យការប្រើ browser OAuth។
រំពឹងថានឹងឃើញ `Hello from MCP OAuth2 Demo!` ក្នុងលទ្ធផលឧបករណ៍ដែលបានបញ្ចប់។ ប្រសិនបើអ្នកទទួលបាន
401 សូមពិនិត្យថា server កំពុងដំណើរការ, terminal ទាំងពីរប្រើ secret ដូចគ្នា,
ហើយ token ត្រូវបានស្នើសុំសម្រាប់ `http://127.0.0.1:8081/mcp`។ បញ្ឈប់ server
ដោយចុច Ctrl+C នៅពេលបញ្ចប់។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីបានជា access token សម្រាប់ API ផ្សេងមិនគ្រប់គ្រាន់នៅទីនេះ? Server
ពិនិត្យ audience របស់ token ធៀបនឹងធនធាន MCP ផ្ទាល់របស់វា។ គំរូមូលដ្ឋាន
ផ្ទៀងផ្ទាត់ព្រំដែននោះ; វាមិនបង្កើតសេវា identity សម្រាប់ផលិតកម្មទេ។

## កុងតឺន័រ

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

កុងតឺន័រប្រើ Java 25។ Host port ដែលបានបោះពុម្ពអាចប្រើបានតែក្នុង loopback ប៉ុណ្ណោះ។
ការដំណើរការកុងតឺន័រដាច់ដោយឡែកពី Maven tests។ ដំណើរការវានៅក្នុង terminal
ដែល `OAUTH_CLIENT_SECRET` នៅតែបានកំណត់ ហើយបញ្ឈប់វាដោយចុច Ctrl+C។

បន្ទាប់ពីលំហាត់ក្នុងម៉ាស៊ីនមូលដ្ឋាន ឬកុងតឺន័រជាជម្រើស សូមលុបអថេរ និង
ការកំណត់ environment នៅក្នុង terminal PowerShell នីមួយៗ៖

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## ការចូលប្រើសម្រាប់ផលិតកម្ម និងការចូលប្រើអន្តរកម្ម

ប្រើ OAuth 2.1 authorization server ខាងក្រៅសម្រាប់ client អន្តរកម្ម ដោយប្រើ
authorization code រួមជាមួយ PKCE, ការផ្ទៀងផ្ទាត់ issuer, សោអចិន្ត្រៃយ៍, token
ដែលកំណត់តាមធនធាន និងមានអាយុខ្លី និង credentials ដែលគ្រប់គ្រងដោយសុវត្ថិភាព។ client របស់គំរូនេះ
grant ប្រភេទ client credentials មិនអនុវត្តការចូលតាម browser, PKCE, CIMD ឬ DCR ទេ។
ការចុះឈ្មោះ Client ថាមវន្ត (DCR) ចុះឈ្មោះ client ជាមួយ authorization
server។ គំរូនេះមិនបញ្ជូន token របស់អ្នកផ្ដល់សេវា model ទៅកាន់ MCP server ទេ។
PKCE ភ្ជាប់ authorization code ទៅនឹង client ដែលបានស្នើសុំវា; វិធីសាស្ត្រ S256
បង្កើត challenge ដោយប្រើមុខងារ hash SHA-256។ CIMD
(ឯកសារមេតាទិន្នន័យ Client ID) ពិពណ៌នាអំពី client តាមរយៈទិន្នន័យមេតាដែលបានផ្សព្វផ្សាយ។
មេរៀន [Entra](../mcp-security-entra/README.md) ពន្យល់អំពីលំហូរ
នេះឱ្យបានលម្អិតបន្ថែម។

ប្រសិនបើប្ដូរអាសយដ្ឋានមូលដ្ឋាន សូមកំណត់រចនាសម្ព័ន្ធ `DEMO_OAUTH_ISSUER` និង
`DEMO_OAUTH_RESOURCE` ឱ្យត្រូវគ្នាជាមួយសំណើ token និងទិន្នន័យមេតា ហើយ
ពិនិត្យបញ្ជីអនុញ្ញាត HTTP។ កុំបង្ហាញ authorization server ដែលដំណើរការក្នុង process នេះ
ជាសេវាផលិតកម្ម។ លំហូរ Entra ID ផ្ទាល់, អ្នកផ្ដល់សេវាខាងក្រៅ, ការដាក់ពង្រាយ Azure
និងកុងតឺន័រ នៅតែជាការផ្ទៀងផ្ទាត់ដាច់ដោយឡែកដែលពឹងផ្អែកលើ credentials។

សូមមើល [តម្រូវការអនុញ្ញាតបច្ចុប្បន្ន](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## ជំហានបន្ទាប់

**មុននេះ:** [ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវសាមញ្ញ](../../03-GettingStarted/11-simple-auth/README.md) ·
**បន្ទាប់:** [Microsoft Entra ID និងការអនុញ្ញាត MCP](../mcp-security-entra/README.md).
ការរចនាការដាក់ពង្រាយ [Azure](./apimoauth.md) គឺជាការរំលឹកឡើងវិញកម្រិតខ្ពស់ដែលអាចជ្រើសរើសបាន។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->