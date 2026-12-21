# Pagbati ng MCP na protektado ng OAuth

Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
at MCP Java SDK 2.2.0. Hanapin ang bersyon ng Spring Boot sa [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Yugto 3 · Katamtaman · Tinatayang 60–120 minuto**, hindi kasama ang pagse-set up,
mga download at paglalaan ng cloud. Kumpletuhin muna ang [Module 02 security](../../02-Security/README.md)
at [simple authentication](../../03-GettingStarted/11-simple-auth/README.md).

Nagbibigay-daan ang OAuth sa isang client na kumuha ng access token para sa isang protektadong resource. Dito, ang
resource ay ang MCP endpoint, at tinutukoy ng audience ng token ang
endpoint na iyon. Gumagamit ang halimbawang ito ng client-credentials grant para sa isang programang kumikilos
sa sarili nitong ngalan; hindi nito ipinapakita ang pag-sign in ng isang user.
Ang access token ay isang JSON Web Token (JWT): isang nilagdaang hanay ng mga claim, kabilang ang
issuer nito, nilalayong audience, at mga pahintulot. Tinutukoy ng scope ang pahintulot na
hinihiling ng client.

Ang **issuer** ay ang authorization server na naglalabas ng token. Ang
**bearer token** ay inihaharap ng client upang ma-access ang nilalayong resource nito,
kaya panatilihin itong lihim. Ipinapaalam ng metadata ng protektadong resource sa client kung aling
resource ang protektado at kung saan mahahanap ang authorization server nito.

> [!WARNING]
> Isa itong lokal na halimbawang panturo para sa komunikasyon ng mga machine, hindi isang provider ng pagkakakilanlan para sa produksyon.
> Nakaimbak sa memorya ang mga client at token, at nagbabago ang mga signing key
> sa pagsisimula. Huwag kailanman mag-deploy ng client secret na pinagsasaluhan o nasa source control.

## Mga matututuhan mo

- Mag-isyu ng access token gamit ang OAuth client credentials grant.
- Tuklasin ang metadata ng protektadong resource gamit ang RFC 9728.
- Humiling ng token para sa MCP resource gamit ang `resource` parameter ng RFC 8707.
- I-validate ang issuer, audience, at `mcp.access` scope ng JWT sa mga kahilingan sa MCP.
- Tumawag ng totoong MCP tool gamit ang opisyal na SDK at bearer authentication.

Matatagpuan ang `hello` MCP tool sa `/mcp`. Walang session o startup
handshake. Nagbibigay ang SDK ng metadata at mga HTTP header para sa bawat kahilingan.

## Pagse-set up

Buksan ang PowerShell sa `05-AdvancedTopics\mcp-oauth2-demo`. Itakda ang
`OAUTH_CLIENT_SECRET` sa isang natatanging lokal na value; huwag itong ilagay sa mga source
file o kasaysayan ng shell. Ilagay ang value kapag sinenyasan:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` inililista nito ang mga setting;
Hindi awtomatikong nilo-load ng Spring Boot ang mga `.env` file.

```powershell
mvn clean verify
```

Nagbibigay ang mga test ng panandaliang lokal na secret, nagsisimula sa isang random na lokal na port, kumukuha ng
token, at gumagamit ng opisyal na SDK upang tuklasin at tawagin ang greeting tool.
Walang ginagamit na kredensyal ng Azure o panlabas na authorization provider.
Dapat magtapos ang build sa `BUILD SUCCESS`. Kung hindi makita ang Maven o Java,
i-install ang mga bersyong nakalista sa itaas at buksan muli ang terminal; kung mabigo ang build,
basahin ang unang error ng Maven sa halip na magpatuloy sa utos ng server.

## Patakbuhin nang lokal

Mula sa direktoryong ito, kapag nakatakda ang `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Nagbi-bind ang serbisyo sa `127.0.0.1:8081`. Pinapayagan lamang ng MCP transport ang mga loopback
Host at Origin header. Kung walang bearer token, ibinabalik ang 401 na may
`WWW-Authenticate` challenge na nagli-link sa metadata ng protektadong resource:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Sa isa pang terminal ng PowerShell, itakda ang kaparehong lokal na `OAUTH_CLIENT_SECRET`,
at pagkatapos ay humiling ng token nang hindi ito isinusulat sa file:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Tinatanggihan ng authorization server ang nawawala o naiibang resource indicator.
Tumatanggap lamang ang resource server ng mga JWT na nilagdaan gamit ang key ng demo na ito, na may
nakakumpig na issuer, MCP resource bilang audience, at kinakailangang scope.

`OAuthMcpProtocolTest.java` ipinapakita kung paano ilakip ang token sa bawat opisyal na
kahilingan ng SDK:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Tumawag sa `client.discover()`, `client.tools().list()`, pagkatapos ay
`client.tool("hello").arguments(Map.of()).call()`. Ang pagbati ay
`Hello from MCP OAuth2 Demo!`; ang resulta ng tool ay may `resultType: "complete"`.
Walang laman ang mga resource at prompt.

Gamit ang kaparehong nasa-memoryang `$token`, tingnan ang pagbati sa pamamagitan ng Inspector:
Nangangailangan ang opsyonal na hakbang na ito ng Node.js **26.14.0** at access sa network upang makuha ang
tinukoy na Inspector package.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Tahasang ipasa ang panahon ng protocol at huwag ilagay ang token sa mga file o source
control. `--stored-auth-only` pinipigilan nito ang hindi inaasahang interactive na pag-sign in; direktang ibinibigay ng
utos na ito ang bearer token sa halip na gumamit ng browser OAuth.
Asahan ang `Hello from MCP OAuth2 Demo!` sa isang kumpletong resulta ng tool. Kung makakuha ka ng
401, tiyaking tumatakbo ang server, ginagamit ng dalawang terminal ang kaparehong secret,
at hiniling ang token para sa `http://127.0.0.1:8081/mcp`. Ihinto ang server
gamit ang Ctrl+C kapag tapos na.

## Suriin ang iyong pagkaunawa

Bakit hindi sapat dito ang access token para sa ibang API? Inihahambing ng server
ang audience ng token sa sarili nitong MCP resource. Bine-validate ng lokal na halimbawang ito
ang hangganang iyon; hindi ito nagtatatag ng serbisyo ng pagkakakilanlan para sa produksyon.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Java 25 ang ginagamit ng container. Loopback-only pa rin ang naka-publish na host port.
Hiwalay ang pagpapatakbo ng container sa mga Maven test. Patakbuhin ito sa terminal
kung saan nakatakda pa rin ang `OAUTH_CLIENT_SECRET` , at ihinto ito gamit ang Ctrl+C.

Pagkatapos ng lokal o opsyonal na pagsasanay sa container, burahin ang mga variable at
setting ng environment sa bawat terminal ng PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produksyon at interactive na pag-sign in

Gumamit ng panlabas na OAuth 2.1 authorization server para sa mga interactive na client, gamit ang
authorization code kasama ang PKCE, mga pagsusuri sa issuer, mga persistent na key, mga token na
may takdang resource at maikling bisa, at mga pinamamahalaang kredensyal. Hindi ipinapatupad ng client
credentials grant ng halimbawang ito ang pag-sign in sa browser, PKCE, CIMD o DCR.
Dynamic Client Registration (DCR) ang nagrerehistro ng client sa isang authorization
server. Hindi ipinapasa ng demo na ito sa MCP server ang mga token ng model provider.
Itinatali ng PKCE ang isang authorization code sa client na humiling nito; ginagamit ng S256
method nito ang hash function na SHA-256 upang bumuo ng challenge. Inilalarawan ng CIMD
(Client ID Metadata Documents) ang client sa pamamagitan ng inilathalang metadata.
Ipinapaliwanag ng [Entra lesson](../mcp-security-entra/README.md) ang interactive na
flow nang mas detalyado.

Kung babaguhin ang lokal na address, ikumpigura ang `DEMO_OAUTH_ISSUER` at
`DEMO_OAUTH_RESOURCE` nang naaayon sa kahilingan ng token at metadata, at
suriin ang mga HTTP allowlist. Huwag ilantad ang authorization server na ito na tumatakbo sa loob ng proseso
bilang serbisyo para sa produksyon. Hiwalay pa rin ang mga daloy ng live na Entra ID, panlabas na provider, pag-deploy sa Azure
at container; nangangailangan ang mga ito ng magkakahiwalay na kredensyal para sa pagpapatunay.

Tingnan ang [kasalukuyang mga kinakailangan sa authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Ano ang susunod

**Nakaraan:** [simple authentication](../../03-GettingStarted/11-simple-auth/README.md) ·
**Susunod:** [Microsoft Entra ID at MCP authorization](../mcp-security-entra/README.md).
Opsyonal na balikan sa mas mataas na antas ang [disenyo ng pag-deploy sa Azure](./apimoauth.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->