# Praktische implementatie

[![MCP-applicaties bouwen, testen en implementeren](../../../translated_images/nl/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Gebruik de onderstaande versiegebonden broncode wanneer de video oudere SDK-syntaxis toont.

In dit hoofdstuk zetten we MCP-concepten om in werkende tools, resources, prompts en
clients. Begin met een lokaal voorbeeld, test het protocolgedrag en bekijk daarna
welke aanvullende maatregelen nodig zijn voor een implementatie op afstand.

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte oefentijd:** 60–120 minuten,
exclusief installatie, downloads en inrichting van de cloud.

## Voordat je begint

Voltooi eerst de lessen over [testen](../03-GettingStarted/08-testing/README.md) en
[implementatie](../03-GettingStarted/09-deployment/README.md) .
Je moet een lokale server kunnen uitvoeren, een client een tool kunnen laten aanroepen en
kunnen uitleggen waarom toegang op afstand authenticatie en autorisatie vereist. Kies
één taal die je kunt lezen; je hoeft niet elke runtime te installeren.

Een **SDK** (software development kit) is een verzameling bibliotheken voor het bouwen van
software. **stdio** (standaardinvoer/uitvoer) hiermee kan een client berichten uitwisselen
met een proces dat hij start. Een **cache** slaat een resultaat op voor mogelijk hergebruik;
cachemetadata geeft een client aan of en hoelang die het resultaat mag hergebruiken. Een
**gateway** staat tussen een client en een server en kan netwerkverzoeken controleren of routeren
.

## Leerdoelen

Na afloop van deze les kun je:

- MCP-functies implementeren met een officiële SDK.
- Werkelijke interacties tussen clients en servers debuggen en testen.
- Herbruikbare tools, resources en prompts bouwen.
- Een workflow ontwerpen die verschillende tools combineert.
- Paginering, foutafhandeling en grenzen van implementatie op afstand uitleggen.

## Oefening: kies één voorbeeld

1. Selecteer één rij en volg de installatie- en testinstructies. Python is een
   handig startpunt als je een server en client samen wilt bekijken.
2. Zoek één geregistreerde tool op en volg de invoer ervan via de clientaanroep
   naar het resultaat. Zoek daarna een resource of prompt, als dat voorbeeld er een bevat.
3. Voer in de tests van het voorbeeld een controle uit met ongeldige invoer. Bepaal of de
   fout een validatiefout, een toolfout of een verbindingsprobleem is.
4. Keer daarna terug voor de oefening en de kenniscontrole hieronder.

De README-bestanden van de voorbeelden gebruiken PowerShell-opdrachten; voer ze uit vanuit de opgegeven
mappen. Installatie en afhankelijkheden verschillen per taal.

| Voorbeeld | SDK-doel | Runtime-doel | Focus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET-SDK `10.0.404` | HTTP-server en lokale Aspire-orkestratie |
| [Java](samples/java/containerapp/README.md) | Java-SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring-integratie en providergrenzen |
| [JavaScript](samples/javascript/README.md) | Modulaire server/client `2.4.0` | Node.js `26.14.0` | Completion-tool, resourcesjabloon, gebeurtenissen |
| [TypeScript](samples/typescript/README.md) | Modulaire server/client `2.4.0` | Node.js `26.14.0` | Getypeerde tegenhanger en gedeelde protocoltests |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Tools, resources, prompts, complete client |
| [Paginering](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Begrensde cataloguspagina's en gevalideerde cursors |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` en `cacheScope` hints, cachemodi, gedeelde opslag |

Dit zijn validatiedoelen, geen garantie dat elke externe host of
service deze revisie ondersteunt. SDK-releases en protocolrevisies hebben
verschillende versienummers. Volg de installatie-instructies en bewijzen van elk voorbeeld.

De completion-tools voor Node en Python gebruiken `demo-model` en gesimuleerde reacties.
Ze roepen geen provider aan en bewijzen niets over de kwaliteit, latentie of het tokengebruik van een echt model.
Tests injecteren waar van toepassing providergrenzen; live cloudaanroepen
zijn afzonderlijke controles.

Officiële verwijzingen:

- [SDK-overzicht](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java-SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript-SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Huidige specificatie](https://modelcontextprotocol.io/specification/2026-07-28/)

## De serverprimitieven implementeren

**Resources** bieden context via URI's. Vraag resources of resourcesjablonen op en
lees vervolgens een specifieke URI. Het Python-voorbeeld biedt `models://` en een
`greeting://{name}` sjabloon. Voor toegang tot resources is nog steeds autorisatie nodig wanneer
de gegevens niet openbaar zijn.

**Prompts** bieden herbruikbare berichten die een applicatie aan een
model kan presenteren. De Python- `review_code` prompt voegt de opgegeven code in een beoordelingsverzoek in
; de code wordt niet uitgevoerd en de beoordeling wordt niet zelf uitgevoerd.

**Tools** bieden aanroepbare bewerkingen met invoerschema's. Een model kan een
aanroep voorstellen, maar de host beheert de uitvoering, goedkeuring door de gebruiker en toegang. Valideer
argumenten, autoriseer de gevraagde bewerking en geef bij fouten een zichtbare melding terug.
Alleen schemavalidatie autoriseert een actie niet.

Lees de gekoppelde broncode in plaats van verouderde fragmenten voor `.tool(...)`, initialisatie,
of callbacks van server naar client te kopiëren. De Node-voorbeelden gebruiken modulaire SDK-
registratie en het moderne `serveStdio` toegangspunt. De Python-client legt
de revisie vast en verstuurt expliciet discovery, zodat de synthetische
cache voor vastgezette discovery van de SDK wordt vermeden.

## Protocolgedrag testen

Het moderne protocol gebruikt geen `initialize`,
`notifications/initialized`, of `Mcp-Session-Id`. Elk verzoek bevat zijn
versie en clientmetadata. Servers implementeren `server/discover`, retourneren
servermetadata en wijzen niet-ondersteunde revisies af.

De tests starten echte clients en servers. Sommige wisselen berichten uit tussen
processen via stdio; andere sturen HTTP-verzoeken naar een loopbackadres, dat
op je eigen machine blijft. Sommige tests bekijken ook de oorspronkelijke berichten,
waaronder het resultaattype en de cachemetadata, en niet alleen de
opgemaakte weergave van Inspector.

De gedeelde Node-suite installeert beide taalvarianten, bouwt TypeScript
en wordt eenmaal vanuit JavaScript uitgevoerd. De Python-suite start ook de programma's voor paginering
en caching. Raadpleeg de README-bestanden voor de exacte opdrachten.

Houd logs voor stdio-servers weg van stdout. Stel eerst vast wat er misging voordat je opnieuw probeert;
een schrijfbewerking opnieuw proberen zonder toepassingssleutel en afstemming kan
het neveneffect herhalen. Een toepassingssleutel is een identificatie die de applicatie
gebruikt om nieuwe pogingen van dezelfde schrijfbewerking te herkennen; de server moet die controleren en registreren
om die bescherming te bieden. Afstemming betekent controleren of de
schrijfbewerking al effect heeft gehad voordat je bepaalt wat je hierna doet. Bekijk voor grotere
overzichten de oefening over [paginering](pagination/README.md).

## Inspector CLI instellen

Inspector is een optionele tool om verzoeken naar een MCP-server te sturen; de
voorbeeldtests vereisen deze niet. Volg de [instructies voor het bouwen vanuit de broncode](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
om Inspector te bouwen `2.18.0`, stel daarna in PowerShell het CLI-pad in:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Keer terug naar de map van het gekozen voorbeeld en voer de gedocumenteerde CLI-opdrachten uit.
Geef altijd `--protocol-era modern`op: ad-hocopdrachten gebruiken anders standaard
legacy. `--connect-timeout 15000` duurt milliseconden. Gebruik één variadische
`--tool-arg` optie voor meerdere `key=value` argumenten.

Hiermee bouw je de CLI, niet de interactieve webapplicatie. Gebruik alleen
niet-gevoelige voorbeeldgegevens en controleer afhankelijkheden voordat je privégegevens gebruikt.

## Een implementatie op afstand beveiligen

Lokale stdio-voorbeelden vertrouwen op het starten van processen vanuit een vertrouwde omgeving. Eén ervan achter een
netwerklistener plaatsen voegt niet automatisch authenticatie of autorisatie toe.
Voor Streamable HTTP moet elk verzoek overeenkomende `Mcp-Method` en, waar
vereist, `Mcp-Name` headers bevatten. Een gateway moet de body en vereiste
metadata behouden, de juiste authenticatie-uitdaging valideren of doorsturen en
de verwijderde sessie-ID- of verouderde `/sse` flow niet opnieuw introduceren.

Azure API Management is een voorbeeld van een gateway. Deze kan beleidsregels toepassen en
het aantal verzoeken beperken, maar de server moet nog steeds controleren of een token ervoor is uitgegeven
en of de aanroeper de gevraagde bewerking mag uitvoeren. Geef een token dat voor een andere resource bedoeld is niet
rechtstreeks door aan een downstreamservice.
Verwijder inloggegevens en gevoelige verzoekinhoud uit logs.

Voer deze implementatieoefening uit nadat het lokale voorbeeld slaagt:

1. Selecteer het HTTP-voorbeeld en documenteer de daadwerkelijke poort, het eindpunt en de runtime.
2. Verpak de huidige broncode, niet een verouderde externe sjabloon waarvan compatibiliteit met het protocol wordt verondersteld.
   Bewaar geheimen in de geheimenopslag van het platform.
3. Configureer HTTPS en autorisatie voordat je openbare toegang inschakelt. Controleer of
   het token voor deze server bedoeld is en alleen de machtigingen verleent die
   de aanroeper nodig heeft.
4. Configureer de verwerking van verzoek-/headers door de gateway en begrens de verzoekgrootte,
   uitvoeringstijd en frequentie.
5. Controleer via de gateway met een echte SDK-client of discovery en een toegestane bewerking werken.
   Controleer ook of ontbrekende tokens, onjuiste doelgroepen, onvoldoende
   machtigingen en conflicterende headers voor de methodenaam/worden afgewezen.
6. Test opschoning, rotatie van inloggegevens en waarneembaarheid zonder tokens
   of ruwe privé-inhoud te loggen.

De lokale voorbeelden configureren geen implementatie op afstand, identiteitsprovider
of gatewaybeleid. Controleer elk onderdeel afzonderlijk voordat je een service openbaar maakt.
Het inrichten van resources kan kosten met zich meebrengen; gebruik een testabonnement en ruim
resources op.

Zie de [autorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en de [beveiligingslessen](../02-Security/README.md) voordat je implementeert.

## Oefening

Ontwerp een workflow voor een probleem binnen jouw vakgebied:

1. Bepaal drie of vier nuttige bewerkingen en de vereiste machtigingen.
2. Teken hoe de host, modelprovider, MCP-client en server met elkaar communiceren.
3. Implementeer één bewerking met het daadwerkelijke SDK-patroon van een uitvoerbaar voorbeeld.
4. Voeg een prompt toe die beschrijft hoe je de bewerking gebruikt zonder extra bevoegdheden toe te kennen.
5. Test geslaagde uitvoering, ongeldige invoer, weigering en een herhaald verzoek.
6. Bepaal voor welke status een expliciete handle, vervaldatum of bewerkingssleutel nodig is.

## Controleer je begrip

1. Wat is het verschil tussen een tool, een resource en een prompt?
2. Waarom autoriseert schemavalidatie alleen een toolaanroep niet?
3. Wat moet een client doen met een pagineringscursor?

**Controle:** Een tool voert een bewerking uit, een resource levert context en een
prompt levert herbruikbare berichten. Autorisatie bepaalt afzonderlijk of
de aanroeper de bewerking mag uitvoeren. Geef de cursor ongewijzigd terug totdat
de server geen volgende cursor meer retourneert.

## Samenvatting en volgende stappen

Je hebt een lokale MCP-bewerking gevolgd en bekeken wat er verandert bij een netwerkgrens.
Ga verder met [paginering](pagination/README.md) en
[caching](caching/README.md) voor gerichte optionele oefeningen en pas daarna toe wat
je hebt geleerd in
[best practices](../08-BestPractices/README.md) en
[casestudy's](../09-CaseStudy/README.md). Bekijk voor een uitgebreidere optionele verdieping
[geavanceerde onderwerpen](../05-AdvancedTopics/README.md).

**Vorige les:** [MCP-servers implementeren](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->