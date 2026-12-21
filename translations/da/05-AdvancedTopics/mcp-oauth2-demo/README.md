# OAuth-beskyttet MCP-hilsen

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
og MCP Java SDK 2.2.0. Find Spring Boot-versionen i [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Trin 3 · Mellemniveau · Anslået 60–120 minutter**, eksklusive opsætning,
downloads og klargøring af cloudmiljøet. Gennemfør først [sikkerhed i modul 02](../../02-Security/README.md)
og [enkel autentificering](../../03-GettingStarted/11-simple-auth/README.md).

OAuth gør det muligt for en klient at hente et adgangstoken til en beskyttet ressource. Her er
ressourcen MCP-endpointet, og tokenets målgruppe identificerer dette
endpoint. Dette eksempel bruger et client credentials-grant til et program, der handler
på egne vegne; det demonstrerer ikke, at en bruger logger ind.
Adgangstokenet er et JSON Web Token (JWT): et signeret sæt claims, herunder
dets udsteder, tilsigtede målgruppe og tilladelser. Et scope angiver en tilladelse,
som klienten anmoder om.

Den **udsteder** er den autorisationsserver, der udsteder tokenet. Et
**bearer-token** præsenteres af en klient for at få adgang til den tilsigtede ressource,
så hold det hemmeligt. Metadata for beskyttede ressourcer fortæller klienten, hvilken
ressource der er beskyttet, og hvor dens autorisationsserver findes.

> [!WARNING]
> Dette er et lokalt læringseksempel for maskine-til-maskine-kommunikation, ikke en produktionsklar identitets
> udbyder. Klienter og tokens lagres i hukommelsen, og signeringsnøgler ændres
> ved opstart. Udrul aldrig en delt klienthemmelighed eller en, der er gemt i kildekoden.

## Det lærer du

- Udstede et adgangstoken med OAuth client credentials-grant.
- Find metadata for beskyttede ressourcer ved hjælp af RFC 9728.
- Anmode om et token til MCP-ressourcen ved hjælp af RFC 8707's `resource` parameter.
- Validere JWT-udstederen, målgruppen og `mcp.access` scope i MCP-anmodninger.
- Kalde et rigtigt MCP-værktøj ved hjælp af det officielle SDK og bearer-autentificering.

Det `hello` MCP-værktøj er tilgængeligt på `/mcp`. Der er ingen session eller opstartshåndtryk
. SDK'et leverer metadata og HTTP-headere for hver anmodning.

## Opsætning

Åbn PowerShell i `05-AdvancedTopics\mcp-oauth2-demo`. Angiv
`OAUTH_CLIENT_SECRET` en unik lokal værdi, og sørg for, at den ikke gemmes i kildekode
eller shellhistorikken. Indtast værdien ved prompten:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` viser indstillingerne;
Spring Boot indlæser ikke automatisk `.env` filer.

```powershell
mvn clean verify
```

Testene angiver en midlertidig lokal hemmelighed, starter en tilfældig lokal port, henter
et token og bruger det officielle SDK til at finde og kalde hilsen-værktøjet.
Der bruges ingen Azure-legitimationsoplysninger eller ekstern autorisationsudbyder.
Bygningen bør slutte med `BUILD SUCCESS`. Hvis Maven eller Java ikke findes,
skal du installere de ovenfor angivne versioner og åbne terminalen igen. Hvis bygningen fejler,
skal du læse den første Maven-fejl i stedet for at fortsætte med serverkommandoen.

## Kør lokalt

Fra denne mappe, med `OAUTH_CLIENT_SECRET` angivet:

```powershell
mvn spring-boot:run
```

Tjenesten lytter på `127.0.0.1:8081`. MCP-transporten tillader kun loopback-
Host- og Origin-headere. En manglende bearer-token giver 401 med en
`WWW-Authenticate` udfordring, der linker til metadata for beskyttede ressourcer:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

I en anden PowerShell-terminal skal du angive den samme lokale `OAUTH_CLIENT_SECRET`,
og derefter anmode om et token uden at skrive det til en fil:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Autorisationsserveren afviser manglende eller anderledes ressourceindikatorer.
Ressourceserveren accepterer kun JWT'er, der er signeret med denne demos nøgle, og som har den
konfigurerede udsteder, MCP-ressourcen som målgruppe og det påkrævede scope.

`OAuthMcpProtocolTest.java` demonstrerer, hvordan tokenet vedhæftes til hver anmodning fra det officielle
SDK:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Kald `client.discover()`, `client.tools().list()`, og derefter
`client.tool("hello").arguments(Map.of()).call()`. Hilsenen er
`Hello from MCP OAuth2 Demo!`; værktøjsresultatet har `resultType: "complete"`.
Ressourcer og prompts er tomme.

Med den samme hemmelighed i hukommelsen `$token`kan du kontrollere hilsenen via Inspector:
Dette valgfrie trin kræver Node.js **26.14.0** og netværksadgang til at hente
den angivne Inspector-pakke.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Angiv protokolperioden eksplicit, og hold tokenet ude af filer og versions
styring. `--stored-auth-only` forhindrer et uventet interaktivt login; denne
kommando angiver bearer-tokenet direkte i stedet for at bruge OAuth via en browser.
Forvent `Hello from MCP OAuth2 Demo!` i et fuldført værktøjsresultat. Hvis du får en
401, skal du kontrollere, at serveren kører, at begge terminaler bruger den samme hemmelighed,
og at tokenet blev anmodet til `http://127.0.0.1:8081/mcp`. Stop serveren
med Ctrl+C, når du er færdig.

## Tjek din forståelse

Hvorfor er et adgangstoken til en anden API ikke tilstrækkeligt her? Serveren
kontrollerer tokenets målgruppe op mod sin egen MCP-ressource. Det lokale eksempel
validerer denne grænse; det etablerer ikke en identitetstjeneste til produktion.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Containeren bruger Java 25. Den offentliggjorte værtport er fortsat kun tilgængelig via loopback.
Kørsel i en container er adskilt fra Maven-testene. Kør den i den terminal,
hvor `OAUTH_CLIENT_SECRET` stadig er angivet, og stop den med Ctrl+C.

Når den lokale øvelse eller den valgfrie containerøvelse er afsluttet, skal du rydde variablerne og
miljøindstillingen i hver PowerShell-terminal:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produktion og interaktivt login

Brug en ekstern OAuth 2.1-autorisationsserver til interaktive klienter med
autorisationskode plus PKCE, kontrol af udsteder, vedvarende nøgler, kortlivede
ressourcebundne tokens og administrerede legitimationsoplysninger. Dette eksempels
client credentials-grant implementerer ikke login via browser, PKCE, CIMD eller DCR.
Dynamisk klientregistrering (DCR) registrerer en klient hos en autorisations
server. Denne demo videresender ikke tokens fra modeludbyderen til MCP-serveren.
PKCE knytter en autorisationskode til den klient, der anmodede om den; dens S256
metode beregner en challenge ved hjælp af hashfunktionen SHA-256. CIMD
(Klient-ID-metadatadokumenter) beskriver en klient via offentliggjorte metadata.
Den [Entra-lektion](../mcp-security-entra/README.md) forklarer det interaktive
flow mere detaljeret.

Hvis du ændrer den lokale adresse, skal du konfigurere `DEMO_OAUTH_ISSUER` og
`DEMO_OAUTH_RESOURCE` ens med tokenanmodningen og metadataene samt
gennemgå tilladelseslisterne for HTTP. Udsæt ikke denne autorisationsserver, der kører i processen,
som en produktionstjeneste. Live Entra ID, eksterne udbydere, Azure-udrulning
og containerflows kræver fortsat separat validering med legitimationsoplysninger.

Se [de gældende autorisationskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Hvad nu?

**Forrige:** [enkel autentificering](../../03-GettingStarted/11-simple-auth/README.md) ·
**Næste:** [Microsoft Entra ID og MCP-autorisering](../mcp-security-entra/README.md).
Designet til [Azure-udrulning](./apimoauth.md) er en valgfri, avanceret gennemgang.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->