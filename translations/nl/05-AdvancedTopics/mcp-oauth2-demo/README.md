# OAuth-beveiligde MCP-begroeting

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
en MCP Java SDK 2.2.0. Je vindt de Spring Boot-versie in [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Fase 3 · Gemiddeld · Geschatte duur: 60–120 minuten**, exclusief installatie,
downloads en cloudinrichting. Voltooi eerst [Module 02-beveiliging](../../02-Security/README.md)
en [eenvoudige authenticatie](../../03-GettingStarted/11-simple-auth/README.md).

Met OAuth kan een client een toegangstoken verkrijgen voor een beschermde resource. Hier is de
resource het MCP-eindpunt en identificeert de audience van het token dat
eindpunt. Dit voorbeeld gebruikt een client-credentials-grant voor een programma dat
namens zichzelf handelt; het demonstreert niet hoe een gebruiker zich aanmeldt.
Het toegangstoken is een JSON Web Token (JWT): een ondertekende set claims, waaronder
de uitgever, de beoogde audience en de machtigingen. Een scope benoemt een machtiging
die de client aanvraagt.

De **uitgever** is de autorisatieserver die het token uitgeeft. Een
**bearertoken** wordt door een client aangeboden om toegang te krijgen tot de bedoelde resource,
dus houd het geheim. Met metadata over beschermde resources kan de client zien welke
resource is beschermd en waar de autorisatieserver te vinden is.

> [!WARNING]
> Dit is een lokaal leervoorbeeld voor machine-naar-machinecommunicatie, geen productie-identiteits
> provider. Clients en tokens worden in het geheugen opgeslagen en ondertekeningssleutels veranderen
> bij het opstarten. Implementeer nooit een gedeeld clientgeheim of een geheim dat in de broncode staat.

## Wat je leert

- Een toegangstoken uitgeven met de OAuth client credentials-grant.
- Metadata van beschermde resources ontdekken met RFC 9728.
- Een token aanvragen voor de MCP-resource met de `resource` parameter van RFC 8707.
- De JWT-uitgever, audience en `mcp.access` scope valideren bij MCP-aanvragen.
- Een echte MCP-tool aanroepen met de officiële SDK en bearer-authenticatie.

De `hello` MCP-tool is beschikbaar op `/mcp`. Er is geen sessie- of opstart-
handshake. De SDK levert metadata en HTTP-headers per aanvraag.

## Installatie

Open PowerShell in `05-AdvancedTopics\mcp-oauth2-demo`. Stel
`OAUTH_CLIENT_SECRET` in op een unieke lokale waarde en houd deze buiten
bronbestanden en de shellgeschiedenis. Voer de waarde in bij de prompt:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` toont de instellingen;
Spring Boot laadt `.env` bestanden niet automatisch.

```powershell
mvn clean verify
```

De tests leveren een tijdelijk lokaal geheim, starten op een willekeurige lokale poort, verkrijgen
een token en gebruiken de officiële SDK om de begroetingstool te ontdekken en aan te roepen.
Er worden geen Azure-referenties of externe autorisatieproviders gebruikt.
De build hoort te eindigen met `BUILD SUCCESS`. Als Maven of Java niet wordt gevonden,
installeer dan de hierboven genoemde versies en open de terminal opnieuw; als de build mislukt,
lees dan de eerste Maven-foutmelding voordat je het servercommando uitvoert.

## Lokaal uitvoeren

Voer vanuit deze map, met `OAUTH_CLIENT_SECRET` ingesteld, het volgende uit:

```powershell
mvn spring-boot:run
```

De service luistert op `127.0.0.1:8081`. Het MCP-transport staat alleen loopback
Host- en Origin-headers toe. Een ontbrekend bearertoken geeft een 401 met een
`WWW-Authenticate` challenge die verwijst naar metadata over beschermde resources:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Stel in een andere PowerShell-terminal hetzelfde lokale geheim `OAUTH_CLIENT_SECRET`,
in en vraag vervolgens een token aan zonder het naar een bestand te schrijven:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

De autorisatieserver weigert ontbrekende of afwijkende resource-indicators.
De resourceserver accepteert alleen JWT's die met de sleutel van deze demo zijn ondertekend, met de
geconfigureerde uitgever, de MCP-resource als audience en de vereiste scope.

`OAuthMcpProtocolTest.java` laat zien hoe je het token toevoegt aan elke aanvraag van de officiële
SDK:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Roep `client.discover()`, `client.tools().list()`aan en vervolgens
`client.tool("hello").arguments(Map.of()).call()`. De begroeting is
`Hello from MCP OAuth2 Demo!`; het toolresultaat heeft `resultType: "complete"`.
geen resources of prompts.

Controleer met dezelfde in-memory `$token`de begroeting via Inspector:
Voor deze optionele stap zijn Node.js **26.14.0** en netwerktoegang nodig om
het opgegeven Inspector-pakket op te halen.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Geef het protocoltijdperk expliciet op en zorg dat het token niet in bestanden of broncode
terechtkomt. `--stored-auth-only` voorkomt een onverwachte interactieve aanmelding; deze
opdracht geeft het bearertoken rechtstreeks door in plaats van browser-OAuth te gebruiken.
Verwacht `Hello from MCP OAuth2 Demo!` in een voltooid toolresultaat. Krijg je een
401, controleer dan of de server actief is, beide terminals hetzelfde geheim gebruiken
en het token is aangevraagd voor `http://127.0.0.1:8081/mcp`. Stop de server
met Ctrl+C wanneer je klaar bent.

## Controleer wat je hebt geleerd

Waarom volstaat een toegangstoken voor een andere API hier niet? De server
controleert de audience van het token aan de hand van de eigen MCP-resource. Het lokale voorbeeld
valideert die grens; het biedt geen productie-identiteitsservice.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

De container gebruikt Java 25. De gepubliceerde hostpoort blijft uitsluitend toegankelijk via loopback.
Het uitvoeren van de container staat los van de Maven-tests. Voer dit uit in de terminal
waar `OAUTH_CLIENT_SECRET` nog steeds is ingesteld, en stop met Ctrl+C.

Wis na de lokale of optionele containeroefening de variabelen en de
omgevingsinstelling in elke PowerShell-terminal:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Productie en interactieve aanmelding

Gebruik voor interactieve clients een externe OAuth 2.1-autorisatieserver met de
autorisatiecodeflow met PKCE, uitgevercontroles, permanente sleutels, kortlevende
resourcegebonden tokens en beheerde referenties. De client-credentials-grant van dit voorbeeld
implementeert geen browseraanmelding, PKCE, CIMD of DCR.
Dynamische clientregistratie (DCR) registreert een client bij een autorisatie
server. Deze demo geeft geen tokens van modelproviders door aan de MCP-server.
PKCE koppelt een autorisatiecode aan de client die deze heeft aangevraagd; de S256
methode leidt een challenge af met behulp van de SHA-256-hashfunctie. CIMD
(Client-ID-metadatadocumenten) beschrijven een client aan de hand van gepubliceerde metadata.
De [Entra-les](../mcp-security-entra/README.md) legt de interactieve
flow uitgebreider uit.

Configureer bij wijziging van het lokale adres `DEMO_OAUTH_ISSUER` en
`DEMO_OAUTH_RESOURCE` in overeenstemming met het tokenverzoek en de metadata, en
controleer de HTTP-allowlists. Stel deze autorisatieserver in hetzelfde proces niet
bloot als productieservice. Live Entra ID, externe providers, Azure-implementatie
en containerflows blijven afzonderlijke validaties waarvoor referenties nodig zijn.

Bekijk de [actuele autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Volgende stap

**Vorige:** [eenvoudige authenticatie](../../03-GettingStarted/11-simple-auth/README.md) ·
**Volgende:** [Microsoft Entra ID en MCP-autorisatie](../mcp-security-entra/README.md).
Het [ontwerp voor Azure-implementatie](./apimoauth.md) is een optionele verdiepende herhaling.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->