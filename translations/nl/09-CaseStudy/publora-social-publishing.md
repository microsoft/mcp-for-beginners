# Casestudy: Publiceren op sociale netwerken vanuit een agent met een externe MCP-server

> **Disclaimer:** Verschillende diensten en open-source projecten kunnen publiceren op sociale netwerken, en een team zou ook elke netwerk-API direct kunnen integreren. Hieronder wordt één uitgewerkt voorbeeld gegeven van hoe een **write-capable remote MCP-server** kan worden ontworpen en gebruikt. Publora is een commerciële dienst met een gratis tier; de hier beschreven patronen zijn van toepassing op elke MCP-server die onomkeerbare acties namens een gebruiker uitvoert.

## Overzicht

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Tijd:** 20–40 minuten, exclusief het instellen van een account.
Voltooi de [documentatiecase](./docs-mcp/README.md) en bekijk de
[beveiliging](../02-Security/README.md). Dit is een oefening op papier; er
is geen Publora-account of toegang tot een sociaal netwerk voor nodig.

Een *schrijfbevoegde* tool wijzigt gegevens of voert een externe actie uit. Een concept is
niet hetzelfde als een afgedwongen goedkeuringspoort. *Idempotentie* betekent dat het herhalen van
hetzelfde verzoek onder een gedocumenteerd contract alleen eenmaal het beoogde effect heeft.
OAuth is een manier waarop een gebruiker een toepassing beperkte toegang kan verlenen zonder
een wachtwoord te delen. PKCE (Proof Key for Code Exchange) helpt een OAuth-
autorisatiecode te beschermen tegen onderschepping.

## Leerdoelen

- Onderscheid een concept van een goedkeuringsgrens die door de server wordt afgedwongen.
- Bepaal wat veilig gedrag is wanneer de uitkomst van een publicatieverzoek onzeker is.

De onderstaande productmogelijkheden worden toegeschreven aan de door de leverancier gepubliceerde
[README op revisie baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
De bronmomentopname en de gehoste dienst verschillen. Het protocol, de publicatie,
het retry- en testgedrag van de gehoste dienst zijn hier niet geverifieerd; geen van beide versies
is hier bevestigd als een implementatie van MCP 2026-07-28.

Een agent kan een bericht opstellen voor verschillende netwerken, elk met een eigen API en
regels voor media. Een publicatietool kan de volgende stap uitvoeren, maar een verkeerde aanroep
kan inhoud openbaar maken. Deze casus richt zich op waarborgen voor die schrijfactie.

## Scenario

Een klein developer-relations team stelt berichten op in een agent (Claude, VS Code, Cursor — de client maakt niet uit). Ze willen dat de agent:

- kan zien welke sociale accounts het team heeft gekoppeld,
- een bericht kan opstellen en bewaren als concept voor menselijke goedkeuring,
- een afbeelding kan toevoegen,
- het kan inplannen op verschillende netwerken op een gekozen tijdstip,
- en later rapporteren over de prestaties ervan.

Cruciaal is dat ze willen dat de agent *niet* per ongeluk kan publiceren terwijl ze nog aan het experimenteren zijn.

## Gebruikte tools

- [Publora MCP Server](https://github.com/publora/mcp-server) — de leverancier
  documenteert een gehoste Streamable HTTP-service met tools voor publiceren, plannen,
  media en accounts. In de huidige README staat dat LinkedIn-analyses
  beschikbaar zijn via de REST API, **niet** gehoste MCP. Vermeldingen in registers en
  toolnamen zijn geen bewijs van protocolconformiteit of veilige autorisatie.

## Conceptuele workflow

De onderstaande reeks beschrijft een beoogde workflow, geen geverifieerde gehoste
uitvoering. Controleer de huidige toolschema's en machtigingen voordat je vertrouwt op
een bewerking. Koppel voor deze les geen account en publiceer geen bericht.

1. **Verbind de server.** De leverancier documenteert aanmelden via de browser voor ondersteunde
   OAuth-clients en API-sleutels voor andere omgevingen. Headless uitvoering houdt niet
   automatisch in dat OAuth niet wordt ondersteund. Controleer de daadwerkelijke mogelijkheden van de client en
   server; neem inloggegevens niet op in vastgelegde configuratie.
2. **Verbindingen weergeven.** De agent roept `list_connections` aan en ontvangt de verbonden accounts met hun identificaties.
3. **Concept.** De agent roept `create_post` *zonder* een gepland tijdstip aan. Het bericht wordt als concept opgeslagen — er wordt niets gepubliceerd.
4. **Media toevoegen.** Openbare URL's van afbeeldingen worden in dezelfde aanroep doorgegeven; de server downloadt ze en valideert ze.
5. **Inplannen.** Nadat een persoon goedkeuring heeft gegeven, `update_post` stelt de status in op ingepland met een ISO 8601-tijdstip.
6. **Meten.** Ontdek welke statistiekentools beschikbaar zijn voor je netwerk.
   De leverancier documenteert `post_stats` voor ondersteunde Mastodon- en Bluesky-accounts;
   raadpleeg de REST API-documentatie voor LinkedIn-analyses in plaats van ervan uit te gaan
   dat de oudere `linkedin_post_stats` MCP-tool nog steeds bestaat op de gehoste service.

## Voorbeeld prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid flowchart

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Technische implementatie

De onderstaande lessen zijn ontwerpvereisten die moeten worden geëvalueerd in een schrijfbevoegde
integratie, geen beweringen dat niet-uitgevoerd gedrag van leveranciers is geverifieerd.

### Open discovery, geauthenticeerde uitvoering

Een implementatie kan de schema's van tools openbaar maken, terwijl autorisatie vereist is
voor uitvoering, of beide afschermen. Ga er niet van uit dat Publora toegang voor
anonieme gebruikers toestaat `tools/list`: de gepubliceerde momentopname van de broncode controleert een API-sleutel voordat
MCP-verzoeken worden afgehandeld
([broncode](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Gebruik voor een implementatie van het huidige protocol metadata per verzoek en
`server/discover`, niet een `initialize` handshake. Gebruik voor OAuth-beveiligde bewerkingen,
volg de vereisten uit de huidige specificatie voor `401` challenge, metadata voor beveiligde resources,
en vereisten voor detectie van autorisatieservers. Open discovery is een implementatie-
keuze, geen toestemming om een tool aan te roepen.

### Registratie: dynamische clientregistratie en wat het vervangt

De leverancier documenteert OAuth-aanmelding via de browser, maar gehoste metadata, PKCE,
het gedrag van refresh-tokens en registratiemechanismen zijn hier niet geverifieerd.
Inspecteer de daadwerkelijke metadata van de beveiligde resource en de bijbehorende autorisatie
server voordat u een registratiestroom kiest.

Dynamische clientregistratie (DCR) laat een client zich registreren bij een autorisatie
server. Beschouw dit in MCP 2026-07-28 als verouderd compatibiliteitsgedrag.
Het aanbevolen alternatief is een Client ID Metadata Document (CIMD): de client
plaatst zijn metadata op een HTTPS-URL die wordt gebruikt als zijn `client_id`. Voorafgaande registratie wordt
ook ondersteund. Clients valideren de issuer van het autorisatieantwoord, gebruiken PKCE,
en vragen tokens aan voor de beoogde resource. Controleer de daadwerkelijke server voordat u
ervan uitgaat dat deze CIMD ondersteunt.

### Toolannotaties zijn geen versiering

Geef tools voor je implementatie nuttige titels en passende aanwijzingen:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, en `openWorldHint`.

Clients kunnen deze hints gebruiken wanneer ze bevestigingskeuzes presenteren. Het zijn
niet-vertrouwde hints, geen afdwinging van autorisatie of goedkeuring; een server moet
zijn eigen regels afdwingen. Controleer de huidige beoordelingsvereisten van elke connector-map
in plaats van uit te gaan van een universeel beleid.

### Maak identificatoren onuitvindbaar

Kopieer platform-ID's uit `list_connections` in plaats van ze te raden.
Valideer op je server die ID's en het eigenaarschap ervan voordat je wijzigingen aanbrengt
of een bericht publiceert. Het afwijzingsgedrag aan de kant van de leverancier is hier niet geverifieerd.

Wijs onbekende of niet-geautoriseerde identificatoren af in plaats van te handelen op basis van een geraden waarde.

### Faal vóór publiceren, met een acteerbaar bericht

Sommige netwerken vereisen media. Controleer de platformspecifieke vereisten voordat
je content inplant en geef een foutmelding die de ontbrekende vereiste aangeeft.

Bijvoorbeeld: "Instagram vereist media — voeg een afbeelding of video toe" is meer
concreet bruikbaar dan een algemene `400` fout.

### Maak herhalingen veilig

Ga er niet van uit dat `create_post` of `update_post` accepteert of afdwingt een
idempotentiesleutel: hun gedrag in de gehoste omgeving is niet geverifieerd. Zoek de actuele
schema's op en lees het retrycontract van de provider. Als een time-out de publicatie
onzeker laat, controleer dan het bestaande bericht voordat je het opnieuw probeert, in plaats van
er nog een te maken.

Voor een server die u beheert, accepteert u een idempotentiesleutel en koppelt u die aan de aanroeper en
het verzoek, wijst u conflicterend hergebruik af en geeft u de vastgelegde uitkomst opnieuw terug bij identieke
herhaalverzoeken. Test dubbele en gelijktijdige verzoeken met een geïnjecteerde provider voor publicatie
voordat u op die garantie vertrouwt.

### Voorzie een manier om te testen zonder iets te publiceren

Gebruik een door de provider gedocumenteerde sandbox of een geïnjecteerde publisher bij het testen van schrijf-
paden. Een verzonnen doeltekenreeks is geen veiligheidsgrens; ga er niet van uit dat deze
publicatie voorkomt.

Scheid voor een server die u beheert testreferenties en bestemmingen af van
productie, test de goedkeuring en afhandeling van dubbele verzoeken, en bevestig dat de
publisher geen verzoek voor een echte account heeft ontvangen. Voer geen mutatieprobes uit alleen
om te ontdekken of er een niet-gedocumenteerde no-op bestaat.

## Oefen en controleer

Gebruik het bovenstaande scenario en schrijf een voorstel in drie stappen: toon het concept en
de bestemming aan een medewerker, leg de goedkeuring vast en plan vervolgens de goedgekeurde inhoud in.
Stel nu dat de aanroep voor het inplannen een time-out krijgt. Voer niet blindelings een tweede schrijfactie uit:
inspecteer eerst het bestaande bericht en het retrycontract van de provider. Een prompt
alleen dwingt geen goedkeuring af; een beleidslaag of afzonderlijke inloggegevens moeten dit
afdwingen.

Als een alleen-lezen ontdekkingsverzoek mislukt, controleer dan de authenticatie van de provider en
de protocoldocumentatie. Test machtigingen niet door naar een echt
account te publiceren. Houd deze oefening op papier als er geen gedocumenteerde sandbox is.

## Samenvatting

- De publicatiestap is verplaatst van een browser naar dezelfde conversatie waarin de inhoud wordt geschreven, en door eerst met concepten te werken blijft een mens betrokken. Wees precies over wat dat inhoudt: een concept is een afspraak, geen grens. Met dezelfde inloggegevens kun je content inplannen of publiceren, dus wie een echte goedkeuringsprocedure nodig heeft, moet die buiten de toolomgeving afdwingen — met aparte inloggegevens of met een beleidslaag vóór de server.
- Verschillen per netwerk — vereisten voor media, threads en instellingen voor reacties — worden één keer in de server afgehandeld in plaats van in elke agent die ermee communiceert.
- De leverancier documenteert meerdere clientintegraties. Of een bepaalde
  integratie ondersteuning biedt voor ontdekking van het huidige protocol of CIMD, moet worden vastgesteld
  via onafhankelijke controle; geen van beide is hier geverifieerd.

## Referenties

- [Publora MCP-server (bron)](https://github.com/publora/mcp-server)
- [Publora API- en MCP-documentatie](https://docs.publora.com)
- [MCP Registry-vermelding: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP-specificatie — Autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-specificatie — Tools en annotaties](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Wat nu?

- Vorige optionele casus: [API Management](./apimsample.md)
- Terug naar: [Overzicht van casestudy's](./README.md)
- Na de casussen: [Geavanceerde onderwerpen](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->