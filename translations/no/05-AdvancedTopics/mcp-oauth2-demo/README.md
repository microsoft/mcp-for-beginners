# OAuth-beskyttet MCP-hilsen

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
og MCP Java SDK 2.2.0. Finn Spring Boot-versjonen i [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Trinn 3 · Middels · Anslått 60–120 minutter**, utenom oppsett,
nedlastinger og klargjøring av skytjenester. Fullfør først [sikkerhet i modul 02](../../02-Security/README.md)
og [enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md).

OAuth lar en klient hente et tilgangstoken for en beskyttet ressurs. Her er
ressursen MCP-endepunktet, og tokenets målgruppe identifiserer dette
endepunktet. Dette eksemplet bruker en klientlegitimasjonsflyt for et program som handler
på egne vegne; det demonstrerer ikke at en bruker logger på.
Tilgangstokenet er et JSON Web Token (JWT): et signert sett med krav, inkludert
utstederen, tiltenkt målgruppe og tillatelser. Et omfang angir en tillatelse
som klienten ber om.

Dette **utstederen** er autorisasjonsserveren som utsteder tokenet. En
**bærertoken** presenteres av en klient for å få tilgang til den tiltenkte ressursen,
så hold det hemmelig. Metadata for beskyttede ressurser forteller klienten hvilken
ressurs som er beskyttet, og hvor autorisasjonsserveren finnes.

> [!WARNING]
> Dette er et lokalt læringseksempel for maskin-til-maskin-kommunikasjon, ikke en identitetsleverandør
> for produksjon. Klienter og token lagres i minnet, og signeringsnøkler endres
> ved oppstart. Distribuer aldri en delt klienthemmelighet eller en som er lagret i kildekoden.

## Hva du vil lære

- Utsted et tilgangstoken med OAuth-flyten for klientlegitimasjon.
- Oppdag metadata for beskyttede ressurser ved hjelp av RFC 9728.
- Be om et token for MCP-ressursen ved hjelp av RFC 8707s `resource` parameter.
- Valider JWT-utstederen, målgruppen og `mcp.access` omfanget på MCP-forespørsler.
- Kall et ekte MCP-verktøy med den offisielle SDK-en og bærertokenautentisering.

Det `hello` MCP-verktøyet er tilgjengelig på `/mcp`. Det finnes ingen økt eller oppstartshåndtrykk.
SDK-en oppgir metadata og HTTP-hoder for hver forespørsel.

## Oppsett

Åpne PowerShell i `05-AdvancedTopics\mcp-oauth2-demo`. Angi
`OAUTH_CLIENT_SECRET` til en unik lokal verdi, og hold den utenfor
kildefiler og skallhistorikk. Skriv inn verdien ved ledeteksten:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` viser innstillingene;
Spring Boot laster ikke automatisk `.env` filer.

```powershell
mvn clean verify
```

Testene oppgir en midlertidig lokal hemmelighet, starter en tilfeldig lokal port, henter
et token og bruker den offisielle SDK-en til å oppdage og kalle hilsenverktøyet.
Ingen Azure-legitimasjon eller ekstern autorisasjonsleverandør brukes.
Byggingen skal avsluttes med `BUILD SUCCESS`. Hvis Maven eller Java ikke blir funnet,
installer versjonene som er oppført ovenfor, og åpne terminalen på nytt; hvis byggingen mislykkes,
les den første Maven-feilen i stedet for å fortsette med serverkommandoen.

## Kjør lokalt

Fra denne katalogen, med `OAUTH_CLIENT_SECRET` angitt:

```powershell
mvn spring-boot:run
```

Tjenesten bindes til `127.0.0.1:8081`. MCP-transporten tillater bare loopback-
og Origin-hoder. Et manglende bærertoken gir 401 med en
`WWW-Authenticate` utfordring som lenker til metadata for beskyttede ressurser:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

I en annen PowerShell-terminal angir du den samme lokale `OAUTH_CLIENT_SECRET`,
og ber deretter om et token uten å skrive det til en fil:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Autorisasjonsserveren avviser manglende eller avvikende ressursindikatorer.
Ressursserveren godtar bare JWT-er signert med nøkkelen i denne demoen, med
konfigurert utsteder, MCP-ressursen som målgruppe og det nødvendige omfanget.

`OAuthMcpProtocolTest.java` viser hvordan tokenet legges ved hver offisielle
SDK-forespørsel:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Kall `client.discover()`, `client.tools().list()`, deretter
`client.tool("hello").arguments(Map.of()).call()`. Hilsenen er
`Hello from MCP OAuth2 Demo!`; verktøyresultatet har `resultType: "complete"`.
Ressurser og prompter er tomme.

Med den samme minnebaserte `$token`kontrollerer du hilsenen gjennom Inspector:
Dette valgfrie trinnet krever Node.js **26.14.0** og nettverkstilgang for å hente
den angitte Inspector-pakken.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Angi protokollæraen eksplisitt, og hold tokenet utenfor filer og kildekode-
kontroll. `--stored-auth-only` forhindrer uventet interaktiv pålogging; denne
kommandoen oppgir bærertokenet direkte i stedet for å bruke OAuth i nettleseren.
Forvent `Hello from MCP OAuth2 Demo!` i et fullført verktøyresultat. Hvis du får en
401, kontroller at serveren kjører, at begge terminalene bruker den samme hemmeligheten,
og at tokenet ble forespurt for `http://127.0.0.1:8081/mcp`. Stopp serveren
med Ctrl+C når du er ferdig.

## Sjekk forståelsen din

Hvorfor er ikke et tilgangstoken for et annet API tilstrekkelig her? Serveren
kontrollerer tokenets målgruppe mot sin egen MCP-ressurs. Det lokale eksemplet
validerer denne grensen; det etablerer ikke en identitetstjeneste for produksjon.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Containeren bruker Java 25. Den publiserte vertsporten er fortsatt begrenset til loopback.
Kjøring i container er atskilt fra Maven-testene. Kjør den i terminalen
der `OAUTH_CLIENT_SECRET` fortsatt er angitt, og stopp den med Ctrl+C.

Etter den lokale eller valgfrie containerøvelsen sletter du variablene og
miljøinnstillingen i hver PowerShell-terminal:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produksjon og interaktiv pålogging

Bruk en ekstern OAuth 2.1-autorisasjonsserver for interaktive klienter, med
autorisasjonskode pluss PKCE, utstederkontroller, vedvarende nøkler, kortlivede
ressursbundne token og administrert legitimasjon. Denne klientens
legitimasjonsflyt implementerer ikke nettleserpålogging, PKCE, CIMD eller DCR.
Dynamisk klientregistrering (DCR) registrerer en klient hos en autorisasjons-
server. Denne demoen videresender ikke modelltilbyderens token til MCP-serveren.
PKCE knytter en autorisasjonskode til klienten som ba om den; S256-
metoden utleder en utfordring ved hjelp av hashfunksjonen SHA-256. CIMD
(Klient-ID-metadatadokumenter) beskriver en klient gjennom publiserte metadata.
Den [Entra-leksjonen](../mcp-security-entra/README.md) forklarer den interaktive
flyten mer detaljert.

Hvis du endrer den lokale adressen, konfigurer `DEMO_OAUTH_ISSUER` og
`DEMO_OAUTH_RESOURCE` konsekvent med tokenforespørselen og metadataene, og
gjennomgå HTTP-tillatelseslistene. Ikke eksponer denne autorisasjonsserveren i prosessen
som en produksjonstjeneste. Direkte Entra ID, ekstern leverandør, Azure-distribusjon
og containerflyter er fortsatt separate valideringer som krever legitimasjon.

Se [gjeldende autorisasjonskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Hva skjer videre

**Forrige:** [enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md) ·
**Neste:** [Microsoft Entra ID og MCP-autorisasjon](../mcp-security-entra/README.md).
Den [Azure-distribusjonsdesignen](./apimoauth.md) er en valgfri avansert gjennomgang.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->