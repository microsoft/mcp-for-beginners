# Planlæg en OAuth-beskyttet MCP-udrulning med Azure

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps hoster containeren; Azure API Management (APIM) er
gatewayen foran dens MCP-slutpunkt.

**Trin 5 · Avanceret · Anslået 60–120 minutter**, uden opsætning, downloads,
og klargøring af cloudressourcer. Gennemfør først [Modul 02-sikkerhed](../../02-Security/README.md),
den [lokale OAuth-lektion](README.md), og [Modul 09](../../09-CaseStudy/README.md).
APIM er en gateway, der kan godkende og videresende forespørgsler, før de når
din backend; den erstatter ikke backendens autorisationstjek.
Ressourcedeling på tværs af oprindelser (CORS) styrer, hvilke browseroprindelser der må læse
svar; det er ikke en erstatning for autorisation.
OpenID Connect (OIDC) er et identitetslag bygget oven på OAuth.

> [!IMPORTANT]
> Dette appendiks er en tjekliste til design af udrulning, ikke en testet Azure-
> udrulningsopskrift. Den uændrede lokale demo er ikke
> klar til offentlig indgående trafik. Ingen Container App, APIM-politik, ekstern identitets-
> udbyder eller cloudlegitimationsoplysninger blev afprøvet af de lokale tests.

## Det lærer du

- Identificere den offentlige MCP-ressource og autorisationsserverens udsteder.
- Beskrive de nødvendige tjek ved gatewayen og backend.
- Planlægge accepttests, før en udrulning kaldes produktionsklar.

## Målversioner og testet kildekode

| Komponent | Mål |
|---|---|
| MCP-specifikation | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Se [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js til Inspector | 26.14.0 |

Begynd med [vejledningen til lokal opsætning og Inspector](README.md). Den faktiske
implementering, ikke endnu et konfigurationseksempel, er facit:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registrerer
  hilsen-værktøjet og loopback-Host/tilladelseslister for Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  adskiller filtrene for autorisationsserver og ressource-server, offentliggør
  metadata for beskyttede ressourcer og validerer udsteder, ressourceaudience og scope.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definerer
  den lokale udsteder, ressource og port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  afprøver lokal udstedelse af tokens, metadata, godkendte MCP-kald og
  afvisning af ugyldige transporttilfælde.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kontrollerer klientkonfiguration og afviser forkerte JWT-udstedere og -audiences.

Disse tests viser ikke, at en gateway bevarer den samme adfærd.
Denne øvelse indeholder ikke en APIM-politik, der kan udrulles.

## Vælg den offentlige ressource og udsteder

Den **udsteder** identificerer den autorisationsserver, der signerer tokens.
Ressource- **audience** identificerer det API, som et token må få adgang til. Et klient-id
identificerer det kaldende program; det er ikke MCP-ressourcens audience.

Følgende er for eksempel designpladsholdere, ikke udrullede slutpunkter:

| Indstilling | Eksempel | Nødvendig overensstemmelse |
|---|---|---|
| Offentlig MCP-ressource | `https://mcp.example.com/mcp` | Klientens `resource` parameter, JWT-audience, APIM-audiencekontrol og backendens audiencekontrol |
| Autorisationsserverens udsteder | `https://login.example.com/tenant` | Udbydermetadata, JWT-udsteder, APIM-tillid og backendtillid |
| Påkrævet tilladelse | `mcp.access` | Tokenets tilladelser og både gatewayens/og backendens autorisationsregler |
| Metadata for beskyttede ressourcer | En offentlig HTTPS-URL, der annonceres i MCP-udfordringen | Metadataenes `resource` er den offentlige MCP-ressource; `authorization_servers` angiver den betroede udsteder |

Brug den offentlige MCP-ressource-URI som audience, selv når APIM tilgår et
andet privat backendværtsnavn. Sørg for, at disse værdier stemmer overens, i stedet for at
svække valideringen, så et klient-id eller et token til et uvedkommende API accepteres.

Eksemplet bruger et lokalt client-credentials-grant og et klientregister i hukommelsen
Ændring af `DEMO_OAUTH_ISSUER` eller
`DEMO_OAUTH_RESOURCE` ændrer demoens adresser; det integrerer ikke en ekstern
identitetsudbyder, gemmer nøgler permanent eller konfigurerer produktionstillid.

Implementér og valider en dedikeret integration med autorisationsserveren til
produktion med vedvarende nøgle- og legitimationsoplysningsadministration før
udrulning. Interaktive klienter kræver OAuth 2.1 authorization code med
PKCE, validering af udsteder i autorisationssvaret og aktuelle krav til klientregistrering,
hvor CIMD foretrækkes frem for forældet DCR. Den lokale maskine-til-maskine-
demo implementerer ikke disse interaktive flows. Følg
[de aktuelle MCP-krav til autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Klargør grænsen for Container App

Brug en selvstændig containerapp til denne brugerdefinerede Java-server. At hoste en container
tilføjer eller opgraderer ikke automatisk MCP-autorisation.

1. Byg og verificer projektet lokalt ved hjælp af [README](README.md), og
   byg derefter [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) i et miljø med Docker. Container-
   kørsel er ikke dækket af de lokale Maven-tests.
2. Planlæg en ingress-målport på **8081**, i overensstemmelse med dette eksempel. Standardværdien
   `SERVER_ADDRESS=127.0.0.1` kan ikke nås via portvideresendelse til containeren.
   Binding inde i containeren med `SERVER_ADDRESS=0.0.0.0` er nødvendig for
   ingress, men gør ikke applikationen klar til offentlig brug.
3. Behold SDK'ets header-validator. Erstat dets lokale tilladelseslister med
   gennemgåede, eksplicitte backend-/og gateway-Host-værdier samt godkendte browseroprindelser
   for den valgte topologi. Fjern ikke validering, og brug ikke ubegrænsede
   jokertegn for at få routing til at virke. Stol kun på videresendte headere fra den
   gateway, du kontrollerer.
4. Foretræk en privat backend, som APIM kan nå, eller begræns backendens ingress til
   det tilsigtede gatewaynetværk. Gør ikke Container App offentligt
   tilgængelig alene for at forenkle gatewaykonfigurationen.
5. Kræv HTTPS ved den offentlige grænse, og valider backendens TLS-certifikater.
   Opbevar legitimationsoplysninger i administrerede hemmeligheder eller Key Vault, ikke i imagelag,
   kommandoer eller kildefiler.
6. Afklar nøglelagring og udbyderintegration, før du tilføjer replikaer.
   Demoens uændrede signeringsnøgler pr. proces er ikke en delt identitets-
   tjeneste og ændres ved genstart.

Se
[MCP på Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
og [Container Apps-ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurer APIM-grænsen

Brug APIM til at beskytte og dirigere det eksisterende MCP-HTTP-slutpunkt. Antag ikke,
at aktivering af en administreret MCP-funktion opgraderer backendprotokollen.

**Valider ved begge grænser.** Konfigurer en passende tokenvaliderings-
politik, der kontrollerer den betroede signatur, udsteder, udløbstid, offentlige MCP-audience
og påkrævede tilladelse, før værktøjsforespørgsler videresendes. Tilpas kontrollen til udbyderens
faktiske format for scope- eller applikationstilladelsesclaim. Behold backendens JWT- og
tilladelsesvalidering aktiveret, selv når APIM validerer den samme forespørgsel.

APIM's `validate-jwt` politik kan bruge en udbyders OpenID Connect-discovery-
dokument til at finde signeringsnøgler. Brug den faktiske udbyders understøttede metadata
og konfiguration af nøglerotation. Denne demo aktiverer ikke OIDC-discovery:
antag ikke, at `/.well-known/openid-configuration` findes, og forveksl ikke
autorisationsserverens discovery med MCP-metadata for beskyttede ressourcer.

**Sørg for, at discovery er tilgængelig.** Videresend metadata for beskyttede ressourcer uden at
kræve det access token, som klienterne forsøger at hente. Bevar 401-
`WWW-Authenticate` udfordringen og dens `resource_metadata` URL. Udfordringen
og metadataene skal indeholde tilgængelige offentlige HTTPS-URL'er, ikke loopback- eller
private containeradresser. Hvis APIM afviser en forespørgsel, før den når
backend, skal APIM's egen 401 indeholde den relevante metadataudfordring.
Hold autorisationsserverens discovery- og token-slutpunkter uden for MCP-værktøjs-
rutens krav om access token; token-slutpunktet kræver stadig sin
udbyders klientgodkendelse.

Den samlede lokale demo udleder sin metadataudfordring fra sin lokale udsteder,
fordi begge roller deler én oprindelse. Hvis autorisationsserveren
adskilles fra MCP-ressourcen, skal logikken tilpasses og testes gennem
gatewayen; det er ikke nok blot at ændre adresseegenskaber.

**Bevar protokollen.** Videresend POST `/mcp`, JSON-brødteksten, herunder
pr. `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, samt de
påkrævede headers til indholdsforhandling. Bevar JSON-RPC-fejl og streaming-
POST-svar uden at erstatte dem med login-HTML, buffere statusopdateringer indtil
afslutning eller indføre en uhensigtsmæssig timeout. Tilføj ikke et startup-handshake,
en sessionsheader eller en genoptagelig GET-transport. Del ikke cachelagrede
MCP-resultater mellem kaldere.

**Videresend ikke uvedkommende tokens.** Det samme bearer-token, der er bundet til MCP-ressourcen,
kan passere APIM til dens egen MCP-backend, hvor det valideres igen.
Det er gatewayvideresendelse for én logisk ressource, ikke tilladelse til at acceptere
et token udstedt til et andet API eller videresende det til en downstream-tjeneste. Hent
separat godkendte legitimationsoplysninger med korrekt målretning til downstream-kald.
Deaktiver aldrig backendvalidering, og erstat ikke audiencekontroller for at få et token
accepteret.

Se [sikring af MCP-adgang i APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
og [referencen til validate-jwt-politikken](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Tjekliste til godkendelse af udrulning

Kør disse kontroller mod den offentlige gateway, og dokumentér de faktiske kommandoer
og resultater, før du beskriver udrulningen som fungerende:

- Et manglende token giver 401 med en tilgængelig udfordring for metadata om beskyttede
  ressourcer; metadataene angiver den offentlige ressource og den betroede udsteder.
- Forkert udsteder, audience eller tilladelser, udløbne tokens og ugyldige signaturer
  afvises af både APIM og backend. Ingen alternativ rute omgår kontrollerne.
- En autoriseret klient med aktuel protokolversion finder serveren, viser værktøjer og kalder
  `hello`, og modtager den forventede hilsen via APIM.
- Råsvar bevarer `resultType`; ikke-understøttede versioner afvises;
  Origin-/og Host-beskyttelse samt begrænsningen til POST forbliver effektive.
- Streaming bevarer, hvor det bruges, statusopdateringer og afslutning. Gatewayens caching,
  CORS, fejlpolitikker og timeouts ændrer ikke MCP-kontrakten.
- Genstart, rotation af signeringsnøgler og test af replikaer bevarer den tilsigtede
  autoriseringsadfærd uden at afsløre tokens i logfiler.

Resultater fra lokal Java og Inspector gælder kun for det lokale eksempel; de
fastslår ikke, hvordan Azure-udrulningen opfører sig. Verificér Azure-ressourcer, routing, politikker,
udbydertillid og udrulningsomkostninger for din egen konfigurerede udrulning.

## Kontrol og næste trin

Hvis en gateway validerer et token, må backend så springe sine egne audience- og
tilladelseskontroller over? Nej. Anvend og verificér autorisation ved begge grænser.
Dette appendiks er en designøvelse, ikke en udrulningsopskrift. Gå tilbage til
[oversigten over avancerede emner](../README.md) for at vælge et andet emne på trin 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->