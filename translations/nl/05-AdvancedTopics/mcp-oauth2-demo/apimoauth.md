# Een OAuth-beveiligde MCP-implementatie met Azure plannen

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps host de container; Azure API Management (APIM) is de
gateway vóór het MCP-eindpunt.

**Fase 5 · Geavanceerd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads,
en cloudinrichting. Voltooi eerst [beveiliging van Module 02](../../02-Security/README.md),
de [lokale OAuth-les](README.md), en [Module 09](../../09-CaseStudy/README.md).
APIM is een gateway die verzoeken kan verifiëren en routeren voordat ze
je backend bereiken; het vervangt de autorisatiecontroles van de backend niet.
Delen van resources tussen verschillende origins (CORS) bepaalt welke browserorigins mogen lezen
reacties; het is geen vervanging voor autorisatie.
OpenID Connect (OIDC) is een identiteitslaag die is gebaseerd op OAuth.

> [!IMPORTANT]
> Deze bijlage is een checklist voor het implementatieontwerp, geen getest Azure-
> implementatierecept. De ongewijzigde lokale demo is niet
> klaar voor publieke ingress. De lokale tests hebben geen Container App, APIM-beleid of externe identiteits-
> provider of cloudreferenties getest.

## Wat je leert

- Identificeer de openbare MCP-resource en de issuer van de autorisatieserver.
- Beschrijf de vereiste controles bij de gateway en de backend.
- Plan acceptatietests voordat je een deployment productierijp noemt.

## Doelversies en geteste broncode

| Component | Doel |
|---|---|
| MCP-specificatie | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Zie [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js voor Inspector | 26.14.0 |

Begin met de [lokale installatie en Inspector-instructies](README.md). De daadwerkelijke
implementatie, in plaats van een tweede configuratievoorbeeld, is de referentie:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registreert
  de begroetingstool en de loopback-Host/Origin-allowlists.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  scheidt filters voor de autorisatieserver en de resourceserver, publiceert
  metadata voor beschermde resources en valideert de issuer, resource-audience en scope.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definieert
  de lokale issuer, resource en poort.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  test lokale tokenuitgifte, metadata, geauthenticeerde MCP-aanroepen en
  gevallen van transportafwijzing.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  controleert de clientconfiguratie en wijst onjuiste JWT-issuers en -audiences af.

Die tests stellen niet vast dat een gateway hetzelfde gedrag behoudt.
Deze oefening levert geen deploybare APIM-policy op.

## Kies de openbare resource en uitgever

De **uitgever** identificeert de autorisatieserver die tokens ondertekent.
De **resource-doelgroep** identificeert de API waartoe een token toegang kan krijgen. Een client-ID
identificeert de aanroepende toepassing; dit is niet de MCP-resource-doelgroep.

De volgende zijn bijvoorbeeld ontwerpplaatsaanduidingen, geen geïmplementeerde eindpunten:

| Instelling | Voorbeeld | Vereiste overeenkomst |
|---|---|---|
| Openbare MCP-resource | `https://mcp.example.com/mcp` | De client- `resource` -parameter, JWT-doelgroep, APIM-doelgroepcontrole en doelgroepcontrole van de backend |
| Uitgever van de autorisatieserver | `https://login.example.com/tenant` | Provider-metadata, JWT-uitgever, APIM-vertrouwen en backend-vertrouwen |
| Vereiste machtiging | `mcp.access` | Tokenmachtigingen en zowel de gateway-/backend-autorisatieregels |
| Metadata van de beschermde resource | Een openbare HTTPS-URL die wordt bekendgemaakt in de MCP-uitdaging | De metadata- `resource` is de openbare MCP-resource; `authorization_servers` vermeldt de vertrouwde uitgever |

Gebruik de openbare MCP-resource-URI als audience, zelfs wanneer APIM een
andere interne hostnaam van de backend bereikt. Houd deze waarden consistent in plaats van
de validatie te versoepelen zodat een client-ID of een token van een niet-gerelateerde API wordt geaccepteerd.

Het voorbeeld gebruikt een lokale client-credentials-grant, een clientregister in het geheugen
en bij het opstarten gegenereerde ondertekeningssleutels. Het wijzigen van `DEMO_OAUTH_ISSUER` of
`DEMO_OAUTH_RESOURCE` wijzigt demo-adressen; het integreert geen externe
identiteitsprovider, bewaart geen sleutels en configureert geen vertrouwensrelaties voor productie.

Implementeer en valideer voor productie een speciale autorisatieserver-
integratie met persistente sleutelrotatie en beheer van inloggegevens vóór
Interactieve clients vereisen de autorisatiecodestroom van OAuth 2.1 met
PKCE, validatie van de uitgever van het autorisatieantwoord en de huidige clientregistratie-
vereisten, waarbij de voorkeur uitgaat naar CIMD boven het verouderde DCR. De lokale machine-naar-machine
demo implementeert die interactieve flows niet. Volg de
[actuele MCP-autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Bereid de grens van de Container App voor

Gebruik een zelfstandige containerapp voor deze aangepaste Java-server. Het hosten van een container
voegt niet automatisch MCP-autorisatie toe of verbetert deze.

1. Bouw en verifieer het project lokaal met de [README](README.md), en
   bouw de [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) in een omgeving met Docker. Container
   uitvoering valt niet onder de lokale Maven-tests.
2. Houd voor de ingress rekening met een doelpoort van **8081**, zoals in dit voorbeeld. De standaardwaarde
   `SERVER_ADDRESS=127.0.0.1` is niet bereikbaar via port forwarding van de container.
   Een binding binnen de container aan `SERVER_ADDRESS=0.0.0.0` is noodzakelijk voor
   ingress, maar maakt de applicatie niet klaar voor openbaar gebruik.
3. Behoud de SDK-headervalidator. Vervang de alleen-lokale toelatingslijsten ervan door
   beoordeelde, expliciete backend-/gateway-Host-waarden en goedgekeurde browser-Origin-waarden
   voor de gekozen topologie. Verwijder de validatie niet en gebruik geen onbeperkte
   wildcards om routing te laten werken. Vertrouw doorgestuurde headers alleen van de
   gateway die u beheert.
4. Geef de voorkeur aan een private backend die bereikbaar is voor APIM, of beperk backend-ingress tot
   het beoogde gateway-netwerk. Maak de Container App niet publiekelijk
   bereikbaar alleen om de configuratie van de gateway te vereenvoudigen.
5. Vereis HTTPS aan de publieke grens en valideer TLS-certificaten van de backend.
   Sla inloggegevens op in beheerde geheimen of Key Vault, niet in imagelagen,
   opdrachten of bronbestanden.
6. Los persistentie van sleutels en integratie met providers op voordat u replica's toevoegt.
   De ondertekeningssleutels per proces van de ongewijzigde demo vormen geen gedeelde
   identiteitsservice en veranderen wanneer de demo opnieuw wordt gestart.

Raadpleeg voor ondersteunde hosting- en ingressopties
[MCP op Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
en [Container Apps-ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configureer de APIM-grens

Gebruik APIM om het bestaande MCP HTTP-eindpunt te beveiligen en te routeren. Ga er niet van uit
dat het inschakelen van een beheerde MCP-functie het backendprotocol bijwerkt.

**Valideren aan beide grenzen.** Configureer een geschikt beleid voor tokenvalidatie
om de vertrouwde handtekening, uitgever, vervaldatum en openbare MCP-doelgroep
en vereiste machtiging te controleren voordat toolaanvragen worden gerouteerd. Stem dit af op de
werkelijke scope- of toepassingsmachtigingsclaimindeling van de provider. Houd validatie van de backend-JWT en
machtigingen ingeschakeld, ook wanneer APIM hetzelfde verzoek valideert.

APIM's `validate-jwt` beleid kan gebruikmaken van de OpenID Connect-discovery van een provider
document om ondertekeningssleutels te vinden. Gebruik de metadata die de daadwerkelijke provider ondersteunt
en de configuratie voor sleutelrotatie. In deze demo is OIDC-discovery niet ingeschakeld:
ga er niet van uit dat `/.well-known/openid-configuration` bestaat en verwar
discovery van de autorisatieserver niet met metadata van beschermde MCP-resources.

**Houd discovery bereikbaar.** Routeer metadata voor beschermde resources zonder
dat de toegangstoken te vereisen die clients proberen te verkrijgen. Behoud de 401
`WWW-Authenticate` challenge en de bijbehorende `resource_metadata` URL. De challenge
en metadata moeten bereikbare openbare HTTPS-URL's bevatten, geen loopbackadressen of
privécontaineradressen. Als APIM een verzoek afwijst voordat het de backend bereikt,
moet de eigen 401 van APIM de juiste metadatachallenge bevatten.
Houd discovery van autorisatieservers en token-endpoints buiten de eis dat de MCP-toolroute een toegangstoken vereist;
het token-endpoint vereist nog steeds de
clientauthenticatie van de provider.

De gecombineerde lokale demo bouwt zijn metadata-uitdaging op basis van zijn lokale issuer
omdat beide rollen dezelfde origin delen. Het scheiden van de autorisatieserver
van de MCP-resource vereist dat die logica wordt aangepast en via
de gateway wordt getest; alleen adresinstellingen wijzigen is niet voldoende.

**Behoud het protocol.** Geef POST `/mcp`, de JSON-body inclusief
per verzoek `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, en de
vereiste headers voor contentonderhandeling. Behoud JSON-RPC-fouten en streaming
POST-antwoorden zonder inlog-HTML te gebruiken, voortgang te bufferen totdat
de verwerking is voltooid, of een ongeschikte time-out op te leggen. Voeg geen opstart-handshake toe,
sessieheader of hervatbaar GET-transport. Deel geen geauthenticeerde
MCP-resultaten tussen aanroepers.

**Stuur geen niet-gerelateerde tokens door.** Dezelfde aan een MCP-resource gebonden bearer-
token kan via APIM naar zijn eigen MCP-backend gaan, waar het opnieuw wordt gevalideerd.
Dat is gatewaydoorgeleiding voor één logische resource, geen toestemming om te accepteren
een token dat voor een andere API is uitgegeven of het door te sturen naar een downstreamservice. Verkrijg
afzonderlijk geautoriseerde, correct op de bestemming afgestemde referenties voor downstreamaanroepen.
Schakel nooit de backendvalidatie uit en vervang audience-controles niet om een token
te accepteren.

Zie [MCP-toegang beveiligen in APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
en de [referentie voor het validate-jwt-beleid](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Checklist voor acceptatie van de implementatie

Voer deze controles uit op de openbare gateway en noteer de daadwerkelijk uitgevoerde opdrachten
en de uitvoer voordat je de uitrol als werkend beschrijft:

- Een ontbrekende token retourneert 401 met een bereikbaar challenge voor metadata van beschermde resources
  ; de metadata identificeert de publieke resource en de vertrouwde uitgever.
- Een onjuiste uitgever, doelgroep, machtigingen, verlopen tokens en ongeldige handtekeningen
  worden zowel door APIM als door de backend afgewezen. Geen alternatieve route slaat controles over.
- Een geautoriseerde client met het huidige protocol ontdekt de server, geeft een lijst weer en roept
  `hello`, en ontvangt de verwachte begroeting via APIM.
- Ruwe reacties behouden `resultType`; niet-ondersteunde versies worden afgewezen;
  Origin/Host-beveiligingen en gedrag waarbij alleen POST is toegestaan blijven van kracht.
- Streaming, indien gebruikt, behoudt voortgang en voltooiing. Caching van de gateway,
  CORS, foutbeleidsregels en time-outs veranderen het MCP-contract niet.
- Herstarts, rotatie van ondertekeningssleutels en replicatietests behouden het beoogde
  autorisatiegedrag zonder tokens in logboeken bloot te leggen.

Lokale Java- en Inspector-resultaten gelden alleen voor het lokale voorbeeld; ze stellen niet vast hoe
Azure-implementaties zich gedragen. Controleer Azure-resources, routering, beleidsregels,
het vertrouwen in providers en de implementatiekosten aan de hand van je eigen geconfigureerde implementatie.

## Controleren en volgende stap

Als een gateway een token valideert, mag de backend dan zijn eigen audience- en
permissiecontroles overslaan? Nee. Pas autorisatie toe en verifieer deze bij beide grenzen.
Deze appendix is een ontwerpoefening, geen implementatiehandleiding. Ga terug naar de
[index met geavanceerde onderwerpen](../README.md) om een ander Stage 5-onderwerp te kiezen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->