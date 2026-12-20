# OAuth-skyddad MCP-hälsning

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
och MCP Java SDK 2.2.0. Hitta Spring Boot-versionen i [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Steg 3 · Medel · Beräknad tidsåtgång 60–120 minuter**, exklusive installation,
nedladdningar och molnkonfiguration. Slutför först [Säkerhet i modul 02](../../02-Security/README.md)
och [enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md).

OAuth gör det möjligt för en klient att få en åtkomsttoken för en skyddad resurs. Här är
resursen MCP-slutpunkten, och tokenens målgrupp identifierar den
slutpunkten. Det här exemplet använder ett flöde med klientautentiseringsuppgifter för ett program som agerar
för egen räkning; det visar inte hur en användare loggar in.
Åtkomsttokenen är en JSON-webtoken (JWT): en signerad uppsättning anspråk, inklusive
dess utfärdare, avsedda målgrupp och behörigheter. Ett omfång anger en behörighet
som klienten begär.

En **utfärdare** är den auktoriseringsserver som utfärdar tokenen. En
**bärartoken** presenteras av en klient för att komma åt den avsedda resursen,
så håll den hemlig. Metadata för skyddade resurser talar om för klienten vilken
resurs som är skyddad och var dess auktoriseringsserver finns.

> [!WARNING]
> Det här är ett lokalt utbildningsexempel för kommunikation mellan maskiner, inte en produktionsidentitets
> leverantör. Klienter och token lagras i minnet, och signeringsnycklar byts ut
> vid start. Distribuera aldrig en delad klienthemlighet eller en som versionshanteras i källkod.

## Det här får du lära dig

- Utfärda en åtkomsttoken med OAuth-flödet för klientautentiseringsuppgifter.
- Hitta metadata för skyddade resurser med RFC 9728.
- Begär en token för MCP-resursen med hjälp av RFC 8707:s `resource` parameter.
- Validera JWT-utfärdaren, målgruppen och `mcp.access` omfånget för MCP-begäranden.
- Anropa ett riktigt MCP-verktyg med det officiella SDK:t och bärarautentisering.

Det `hello` MCP-verktyget är tillgängligt på `/mcp`. Det finns ingen session eller start
handskakning. SDK:t tillhandahåller metadata och HTTP-rubriker för varje begäran.

## Konfiguration

Öppna PowerShell i `05-AdvancedTopics\mcp-oauth2-demo`. Ange
`OAUTH_CLIENT_SECRET` till ett unikt lokalt värde och håll det borta från källkod
filer och skalmiljöns historik. Ange värdet vid prompten:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` visar inställningarna;
Spring Boot läser inte automatiskt in `.env` filer.

```powershell
mvn clean verify
```

Testerna tillhandahåller en tillfällig lokal hemlighet, startar på en slumpmässig lokal port, hämtar
en token och använder det officiella SDK:t för att hitta och anropa hälsningsverktyget.
Inga Azure-autentiseringsuppgifter eller externa auktoriseringsleverantörer används.
Bygget ska avslutas med `BUILD SUCCESS`. Om Maven eller Java inte hittas,
installerar du versionerna som anges ovan och öppnar terminalen igen; om bygget misslyckas
läser du det första Maven-felet i stället för att gå vidare till serverkommandot.

## Kör lokalt

Från den här katalogen, med `OAUTH_CLIENT_SECRET` inställt:

```powershell
mvn spring-boot:run
```

Tjänsten lyssnar på `127.0.0.1:8081`. MCP-transporten tillåter endast loopback-
Host- och Origin-rubriker. En saknad bärartoken ger status 401 med en
`WWW-Authenticate` utmaning som länkar till metadata för skyddade resurser:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

I en annan PowerShell-terminal anger du samma lokala `OAUTH_CLIENT_SECRET`,
och begär sedan en token utan att skriva den till en fil:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Auktoriseringsservern avvisar saknade eller avvikande resursindikatorer.
Resursservern godtar endast JWT:er som signerats med den här demonens nyckel, med den
konfigurerade utfärdaren, MCP-resursen som målgrupp och det obligatoriska omfånget.

`OAuthMcpProtocolTest.java` visar hur tokenen bifogas till varje officiell
SDK-begäran:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Anropa `client.discover()`, `client.tools().list()`, sedan
`client.tool("hello").arguments(Map.of()).call()`. Hälsningen är
`Hello from MCP OAuth2 Demo!`; verktygsresultatet har `resultType: "complete"`.
Resurser och prompter är tomma.

Med samma `$token`i minnet kontrollerar du hälsningen med Inspector:
Det här valfria steget kräver Node.js **26.14.0** och nätverksåtkomst för att hämta
det angivna Inspector-paketet.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Ange protokollversionen uttryckligen och håll tokenen borta från filer och versionshantering
. `--stored-auth-only` förhindrar en oväntad interaktiv inloggning; det här
kommandot skickar bärartokenen direkt i stället för att använda OAuth via webbläsaren.
Räkna med `Hello from MCP OAuth2 Demo!` i ett slutfört verktygsresultat. Om du får
401 kontrollerar du att servern körs, att båda terminalerna använder samma hemlighet
och att tokenen begärdes för `http://127.0.0.1:8081/mcp`. Stoppa servern
med Ctrl+C när du är klar.

## Kontrollera vad du har lärt dig

Varför räcker inte en åtkomsttoken för ett annat API här? Servern
kontrollerar tokenens målgrupp mot sin egen MCP-resurs. Det lokala exemplet
validerar den gränsen; det etablerar inte en produktionsidentitetstjänst.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Containern använder Java 25. Den publicerade värdporten är fortfarande begränsad till loopback.
Körning i container är separat från Maven-testerna. Kör den i terminalen
där `OAUTH_CLIENT_SECRET` fortfarande är inställt och stoppa den med Ctrl+C.

När den lokala övningen eller den valfria containerövningen är klar rensar du variablerna och
miljöinställningen i varje PowerShell-terminal:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produktion och interaktiv inloggning

Använd en extern OAuth 2.1-auktoriseringsserver för interaktiva klienter, med
auktoriseringskod plus PKCE, kontroller av utfärdare, beständiga nycklar, kortlivade
resursbundna token och hanterade autentiseringsuppgifter. Den här demonens flöde med klientautentiseringsuppgifter
implementerar inte inloggning via webbläsare, PKCE, CIMD eller DCR.
Dynamisk klientregistrering (DCR) registrerar en klient hos en auktoriserings
server. Den här demon skickar inte modellleverantörstoken vidare till MCP-servern.
PKCE knyter en auktoriseringskod till klienten som begärde den; dess S256-
metod härleder en utmaning med hjälp av SHA-256-hashfunktionen. CIMD
(metadata­dokument för klient-ID:n) beskriver en klient genom publicerade metadata.
Den [Entra-lektionen](../mcp-security-entra/README.md) förklarar det interaktiva
flödet mer ingående.

Om du ändrar den lokala adressen konfigurerar du `DEMO_OAUTH_ISSUER` och
`DEMO_OAUTH_RESOURCE` i enlighet med tokenbegäran och metadata, och
granskar HTTP-tillåtelselistorna. Exponera inte den här auktoriseringsservern i processen
som en produktionstjänst. Flöden för live Entra ID, externa leverantörer, Azure-distribution
och containrar kräver separata valideringar med autentiseringsuppgifter.

Se de [aktuella auktoriseringskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Nästa steg

**Föregående:** [enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md) ·
**Nästa:** [Microsoft Entra ID och MCP-auktorisering](../mcp-security-entra/README.md).
Utformningen för [Azure-distribution](./apimoauth.md) är en valfri fördjupning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->