# Salamu ya MCP iliyolindwa kwa OAuth

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
na MCP Java SDK 2.2.0. Tafuta toleo la Spring Boot katika [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Hatua ya 3 · Kati · Makadirio ya dakika 60–120**, bila kujumuisha usanidi,
upakuaji na utoaji wa rasilimali za wingu. Kamilisha kwanza [Usalama wa Moduli ya 02](../../02-Security/README.md)
na [uthibitishaji rahisi](../../03-GettingStarted/11-simple-auth/README.md).

OAuth huruhusu mteja kupata tokeni ya ufikiaji kwa rasilimali iliyolindwa. Hapa
rasilimali ni kituo cha mwisho cha MCP, na hadhira ya tokeni hutambulisha
kituo hicho cha mwisho. Mfano huu unatumia utoaji wa kitambulisho cha mteja kwa programu inayofanya kazi
kwa niaba yake yenyewe; hauonyeshi mtumiaji akiingia.
Tokeni ya ufikiaji ni Tokeni ya Wavuti ya JSON (JWT): seti ya madai iliyotiwa saini, ikijumuisha
mtoaji wake, hadhira inayokusudiwa na ruhusa. Wigo hutaja ruhusa
inayoombwa na mteja.

The **mtoaji** ni seva ya uidhinishaji inayotoa tokeni. A
**tokeni ya mwasilishaji** huwasilishwa na mteja ili kufikia rasilimali inayokusudiwa,
kwa hiyo ihifadhi kwa siri. Metadata ya rasilimali iliyolindwa humwambia mteja ni
rasilimali gani imelindwa na mahali pa kupata seva yake ya uidhinishaji.

> [!WARNING]
> Huu ni mfano wa kujifunzia wa ndani kati ya mashine, si mtoa huduma wa utambulisho wa uzalishaji
> wa kibiashara. Wateja na tokeni huhifadhiwa kwenye kumbukumbu, na funguo za kutia saini hubadilika
> wakati wa kuwasha. Usitumie kamwe siri ya mteja inayoshirikiwa au kuhifadhiwa kwenye msimbo wa chanzo.

## Utajifunza nini

- Kutoa tokeni ya ufikiaji kwa utoaji wa kitambulisho cha mteja wa OAuth.
- Kugundua metadata ya rasilimali iliyolindwa kwa kutumia RFC 9728.
- Kuomba tokeni ya rasilimali ya MCP kwa kutumia `resource` kigezo cha RFC 8707.
- Kuthibitisha mtoaji wa JWT, hadhira na `mcp.access` wigo kwenye maombi ya MCP.
- Kuita zana halisi ya MCP kwa kutumia SDK rasmi na uthibitishaji wa mwasilishaji.

The `hello` zana ya MCP inapatikana katika `/mcp`. Hakuna kikao wala mawasiliano ya
kuanza. SDK huambatisha metadata na vichwa vya HTTP kwa kila ombi.

## Usanidi

Fungua PowerShell katika `05-AdvancedTopics\mcp-oauth2-demo`. Weka
`OAUTH_CLIENT_SECRET` kuwa thamani ya kipekee ya ndani, na usiiweke kwenye msimbo wa chanzo
au historia ya ganda. Ingiza thamani unapoombwa:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` huorodhesha mipangilio;
Spring Boot haipakii kiotomatiki `.env` faili.

```powershell
mvn clean verify
```

Majaribio hutoa siri ya muda ya ndani, huwasha mlango wa ndani wa nasibu, hupata
tokeni, na hutumia SDK rasmi kugundua na kuita zana ya salamu.
Hakuna vitambulisho vya Azure wala mtoa huduma wa nje wa uidhinishaji unaotumika.
Mchakato wa ujenzi unapaswa kukamilika kwa `BUILD SUCCESS`. Ikiwa Maven au Java haipatikani,
sakinisha matoleo yaliyoorodheshwa hapo juu na ufungue upya terminal; ikiwa ujenzi utashindwa,
soma hitilafu ya kwanza ya Maven badala ya kuendelea na amri ya seva.

## Endesha ndani ya kompyuta

Kutoka kwenye saraka hii, huku `OAUTH_CLIENT_SECRET` ikiwa imewekwa:

```powershell
mvn spring-boot:run
```

Huduma hufungamana na `127.0.0.1:8081`. Usafirishaji wa MCP huruhusu tu vichwa vya Host na Origin vya
loopback. Kukosekana kwa tokeni ya mwasilishaji hurejesha 401 yenye
`WWW-Authenticate` changamoto inayounganisha na metadata ya rasilimali iliyolindwa:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Katika terminal nyingine ya PowerShell, weka ileile ya ndani `OAUTH_CLIENT_SECRET`,
kisha omba tokeni bila kuiandika kwenye faili:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Seva ya uidhinishaji hukataa viashiria vya rasilimali vilivyokosekana au tofauti.
Seva ya rasilimali hukubali JWT zilizotiwa saini kwa ufunguo wa onyesho hili pekee, zenye
mtoaji aliyesanidiwa, rasilimali ya MCP kama hadhira, na wigo unaohitajika.

`OAuthMcpProtocolTest.java` huonyesha jinsi ya kuambatisha tokeni kwa kila ombi la
SDK rasmi:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Ita `client.discover()`, `client.tools().list()`, kisha
`client.tool("hello").arguments(Map.of()).call()`. Salamu ni
`Hello from MCP OAuth2 Demo!`; matokeo ya zana yana `resultType: "complete"`.
Rasilimali na vidokezo havina kitu.

Kwa kutumia ileile ya ndani ya kumbukumbu `$token`, angalia salamu kupitia Inspector:
Hatua hii ya hiari inahitaji Node.js **26.14.0** na ufikiaji wa mtandao ili kupata
kifurushi maalum cha Inspector.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Taja wazi kipindi cha itifaki na usiweke tokeni kwenye faili wala msimbo wa
chanzo. `--stored-auth-only` huzuia kuingia kwa mwingiliano kusikotarajiwa; amri hii
hutoa tokeni yake ya mwasilishaji moja kwa moja badala ya kutumia OAuth ya kivinjari.
Tarajia `Hello from MCP OAuth2 Demo!` katika matokeo ya zana yaliyokamilika. Ukipata
401, hakikisha seva inaendesha, terminal zote mbili zinatumia siri ileile,
na tokeni iliombwa kwa ajili ya `http://127.0.0.1:8081/mcp`. Simamisha seva
kwa Ctrl+C ukimaliza.

## Pima uelewa wako

Kwa nini tokeni ya ufikiaji ya API nyingine haitoshi hapa? Seva
hukagua hadhira ya tokeni dhidi ya rasilimali yake yenyewe ya MCP. Mfano wa ndani
huthibitisha mpaka huo; hauanzishi huduma ya utambulisho wa uzalishaji.

## Kontena

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kontena linatumia Java 25. Mlango wa mwenyeji uliochapishwa hubaki kuwa wa loopback pekee.
Utekelezaji wa kontena ni tofauti na majaribio ya Maven. Endesha katika terminal
ambapo `OAUTH_CLIENT_SECRET` bado imewekwa, na usimamishe kwa Ctrl+C.

Baada ya zoezi la ndani au la hiari la kontena, futa vigeu na
mipangilio ya mazingira katika kila terminal ya PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Uzalishaji na kuingia kwa mwingiliano

Tumia seva ya nje ya uidhinishaji ya OAuth 2.1 kwa wateja wa mwingiliano, pamoja na
msimbo wa uidhinishaji na PKCE, ukaguzi wa mtoaji, funguo endelevu, tokeni za
muda mfupi zilizofungamanishwa na rasilimali, na vitambulisho vinavyosimamiwa. Kitambulisho cha mteja cha mfano huu
hakitekelezi kuingia kwa kivinjari, PKCE, CIMD au DCR.
Usajili wa Mteja Unaobadilika (DCR) husajili mteja kwenye seva ya
uidhinishaji. Onyesho hili halipitishi tokeni za mtoa huduma wa modeli hadi seva ya MCP.
PKCE hufungamanisha msimbo wa uidhinishaji na mteja aliyeuomba; mbinu yake ya S256
hutengeneza changamoto kwa kutumia heshi ya SHA-256. CIMD
(Nyaraka za Metadata za Kitambulisho cha Mteja) hueleza mteja kupitia metadata iliyochapishwa.
Somo la [Entra](../mcp-security-entra/README.md) linaeleza mtiririko wa
mwingiliano kwa undani zaidi.

Ukibadilisha anwani ya ndani, sanidi `DEMO_OAUTH_ISSUER` na
`DEMO_OAUTH_RESOURCE` kwa namna inayolingana na ombi la tokeni na metadata, na
kagua orodha za HTTP zinazoruhusiwa. Usifichue seva hii ya uidhinishaji iliyo ndani ya mchakato
kama huduma ya uzalishaji. Mitiririko ya Entra ID ya moja kwa moja, watoa huduma wa nje, upelekaji wa Azure
na kontena bado inahitaji uthibitishaji tofauti unaotegemea vitambulisho.

Tazama [mahitaji ya sasa ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Hatua inayofuata

**Iliyotangulia:** [uthibitishaji rahisi](../../03-GettingStarted/11-simple-auth/README.md) ·
**Inayofuata:** [Microsoft Entra ID na uidhinishaji wa MCP](../mcp-security-entra/README.md).
Muundo wa [upelekaji wa Azure](./apimoauth.md) ni marudio ya hiari ya kiwango cha juu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->