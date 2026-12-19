# Community en bijdragen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte tijd:** 20–40 minuten, exclusief de voorbereiding.
De optionele [praktische CSV-oefening](samples/python/README.md) duurt naar schatting
45–90 minuten, exclusief de voorbereiding.

**Voordat u begint:** Voltooi de [geavanceerde onderwerpen van Module 05](../05-AdvancedTopics/README.md),
of neem de lessen door indien nodig. U moet weten hoe een MCP-client een
tool van een server aanroept en vertrouwd zijn met het lezen van Python-functies en JSON. Voor de
optionele oefening hebt u ook een terminal en Python nodig; de voorbeeld-README
bevat installatie-instructies.

[![Bijdragen aan MCP: tools, documentatie, code en meer](../../../translated_images/nl/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Selecteer de afbeelding om de les te bekijken. Gebruik de hieronder vermelde bron voor de juiste versie wanneer
de video verouderde SDK-syntaxis of procedures voor bijdragen toont.

## Overzicht

Draag bij aan het Model Context Protocol (MCP) via documentatie, probleem
meldingen, softwareontwikkelingskit (SDK) reparaties en onafhankelijk onderhouden
servers. In deze les wordt advies voor de community gecombineerd met een uitvoerbare tool voor
door komma's gescheiden waarden (CSV), een tekstformaat voor tabelgegevens.

Een SDK is een bibliotheek die je helpt het protocol te implementeren. Het voorbeeld gebruikt
Python SDK `mcp==2.3.0` en CPython `3.13.17`. De pakketversie en de
protocolrevisie zijn verschillende identificatiegegevens.

## Leerdoelen

Aan het einde van deze les kun je:

- Vind de juiste MCP-community en het juiste kanaal voor bijdragen.
- Maak onderscheid tussen wijzigingen aan de specificatie en bijdragen aan SDK's en servers.
- Voer een aangepaste MCP-tool uit en verken deze.
- Bereid een gerichte bijdrage voor met reproduceerbaar bewijs.
- Leg uit hoe je een server kunt delen zonder een API voor pakketten op protocolniveau te verzinnen.

## Het MCP-community-ecosysteem

Protocolbeheerders, SDK-beheerders, serverauteurs, integratieaanbieders,
en gebruikers dragen bij in verschillende repositories. Begin met de
bijdragehandleiding van het project in plaats van aan te nemen dat overal één proces geldt.
Een **issue** beschrijft een probleem of voorstel; een **pull request (PR)** stelt
een specifieke wijziging voor die anderen kunnen beoordelen. Een server stelt bewerkingen beschikbaar die
**tools**, en een client vraagt die bewerkingen namens zijn host aan.

### Officiële kanalen en bronnen

- [MCP GitHub-organisatie](https://github.com/modelcontextprotocol)
- [MCP-documentatie](https://modelcontextprotocol.io/)
- [MCP-specificatie](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Communicatiekanalen van MCP](https://modelcontextprotocol.io/community/communication)
- [Werk- en belangengroepen](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referentieservers](https://github.com/modelcontextprotocol/servers)
- [Overzicht van officiële SDK's](https://modelcontextprotocol.io/docs/sdk)
- [MCP-register](https://modelcontextprotocol.io/registry/about)

### Hulpbronnen voor de gemeenschap

Door de community onderhouden mappen zoals
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) en
[PulseMCP](https://www.pulsemcp.com/) helpen je projecten te ontdekken. Ze vormen geen
bewijs dat een server veilig is, wordt onderhouden of compatibel is met je host.
Bekijk de broncode, releasegeschiedenis, gevraagde machtigingen en testresultaten.
Gebruik de officiële communicatiepagina om actuele discussiekanalen te vinden
in plaats van te vertrouwen op een niet-geverifieerde uitnodiging of tag.

## Bijdragen aan MCP

### Kies de juiste bijdrage

Een **schema** beschrijft de structuur van gegevens. Een **regressietest** vangt een
eerder waargenomen probleem op als het terugkeert.

| Bijdrage | Bewijs om toe te voegen |
| --- | --- |
| Specificatie of schema | Probleem, revisie, groepsdiscussie, prototype |
| SDK-bugfix | Exacte release, reproductie, falende regressietest |
| Documentatie | Correctie onderbouwd met bronnen, links, uitvoerbare voorbeelden |
| Nieuwe tool of server | Versies, schema's, grenzen, tests, installatie |
| Ondersteuning van de community | Reproductiedetails zonder privégegevens |

Gebruik de gids voor bijdragen aan specificaties voor protocolwijzigingen, de betreffende
issue-tracker van de SDK voor SDK-bugs, en de gids in de documentatierepository
voor documentatiefixes. Nieuwe servers kunnen in hun eigen repositories staan.

Documentatie, het triëren van issues, testen, mentorschap en verbeteringen op het gebied van toegankelijkheid
zijn ook waardevolle bijdragen. Volg de gedragscode van elke repository,
licentie, vereisten voor bijdragen en beleid voor het bekendmaken van AI-ondersteuning.

### Proces voor het bijdragen aan specificaties

De [officiële handleiding voor bijdragen](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
vereist concreet implementatiebewijs en leidt voorstellen via het
[Voorstel tot verbetering van de specificatie (SEP) proces](https://modelcontextprotocol.io/community/sep-guidelines).
Bespreek een voorstel met de relevante werkgroep voordat u het opstelt, en
verkrijg sponsoring voordat u een SEP-pullrequest markeert als gereed voor beoordeling.

Op de gecontroleerde datum kunnen alleen leden van de `modelcontextprotocol` GitHub
organisatie pull requests naar de specificatierepository openen.
Niet-leden moeten de issue-sjablonen of werkgroepen gebruiken om een wijziging
te laten beoordelen. Deze beperking is geen algemene regel voor SDK's of onafhankelijke
serverrepositories; raadpleeg hun eigen handleidingen.

### Stel de doelrepository in

Volg voor specificatiewerk de actuele
[installatie-instructies](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Gebruik de bijbehorende `.nvmrc` (Node-versie) en lockfile (afhankelijkheidsversies), niet de
runtimevereisten van een niet-gerelateerde SDK. De onderstaande scriptnamen zijn gecontroleerd aan de hand van
[`package.json` op `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Taak | Upstreamscript |
| --- | --- |
| TypeScript-schemasource valideren | `npm run check:schema:ts` |
| Schemaartefacten opnieuw genereren | `npm run generate:schema` |
| Documentatie controleren | `npm run check:docs` |
| Broncode en documentatie opmaken | `npm run format` |
| Documentatie vooraf bekijken | `npm run serve:docs` |

De lokale CSV-oefening voert deze upstream-opdrachten niet uit. Voor sommige is een
POSIX-compatibele shell nodig, zoals Bash; raadpleeg de upstream-handleiding voor jouw
omgeving. Bewerk gegenereerde schema-artefacten niet handmatig.

## Bijdrageoefening: een lokale CSV-server

Een MCP-tool is een bewerking die door een server beschikbaar wordt gesteld, geen subklasse van een
protocolgedefinieerde "standaardbibliotheek". Dit door het curriculum geschreven voorbeeld maakt gebruik van
de officiële Python-SDK `MCPServer` en `@mcp.tool()` API's.

Open de [uitvoerbare voorbeeldcode en installatie-instructies](samples/python/README.md).
De oefening is optioneel: je kunt de richtlijnen voor bijdragen lezen en doorgaan
naar Module 07 zonder iets te installeren. Het communiceert via standaard
invoer en uitvoer (stdio), een lokaal kanaal tussen processen.
De volledige broncode is:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): vat CSV samen, filter rijen op een
  letterlijke subtekenreeks of zet rijen om in JSON-compatibele records.
- [Client](../../../06-CommunityContributions/samples/python/client.py): start de server via stdio en verstuur
  ontdekkingsverzoeken, vermeld de tool en test elke bewerking.
- [Tests](../../../06-CommunityContributions/samples/python/test_csv_server.py): controleer CSV-gedrag en begrensde
  invoer, zichtbare fouten en daadwerkelijke protocolverzoeken.

De oefening accepteert alleen CSV-tekst. Deze haalt geen URL's op, leest geen lokale bestanden,
laadt geen modellen en vereist geen pandas. De invoer is beperkt tot 16.384 bytes UTF-8
(een tekencodering), 100 gegevensrijen en 32 kolommen. De oefening weigert
dubbele of lege kopteksten en inconsistente rijbreedtes. CSV-waarden blijven
strings: conversie detecteert geen
numerieke typen, voert geen formules uit en wijzigt geen bestanden.

### Draag een bugfix bij

Stel dat een CSV-filter de zoekwaarde van een gebruiker ten onrechte behandelt als een reguliere
expressie. Een letterlijk `.` zou dan bijna elke rij matchen in plaats van een
punt. Het voorbeeld
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) geeft het beoogde
gedrag weer met een echte toolaanroep. Dit is een curriculumoefening, geen bewering
dat een officiële SDK die bug bevat.

Voor een bijdrage aan een bestaand project:

1. Reproduceer het gemelde gedrag met exact dezelfde release.
2. Voeg een gerichte regressietest toe die vóór de fix faalt.
3. Voer de kleinst mogelijke correctie door en voer de voorgeschreven controles van het project uit.
4. Beschrijf in je PR de oorzaak, het verwachte gedrag en de waargenomen resultaten.

### Breid de tool uit

Kies één verbetering, zoals het selecteren van een subset kolommen. Definieer het
invoer-/uitvoercontract, behoud de bestaande grenzen, wijs onbekende kolommen af,
en voeg een echte clienttest toe voordat je de implementatie wijzigt. Geef geen
succesbericht voor een bewerking die niet is geïmplementeerd.

De server implementeert al samenvatting, filtering en conversie. Een transform
bewerking wordt bewust niet aangekondigd; het toevoegen ervan is een uitbreidingstaak,
geen onafgemaakt pad dat verborgen zit achter een succesvol antwoord.

### Begrijp het huidige protocolgedrag

MCP `2026-07-28` bevat bij elk verzoek de versie, identiteit en mogelijkheden;
het gebruikt geen initialisatiehandshake of MCP-sessie-ID. Zie
[versiebeheer en compatibiliteit](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

De voorbeeldclient doet een verzoek `server/discover` om de server te vragen welke protocolversies
en mogelijkheden het ondersteunt. Het controleert het antwoord en selecteert de
doelrevisie. De vastgezette Python-client kan anders een lokaal aangemaakt
resultaat van de ontdekkingsprocedure gebruiken, dus het expliciete verzoek controleert de daadwerkelijke server. Vervolgens
somt de tool op en voert echte stdio-aanroepen uit.

De SDK genereert en valideert het invoerschema van de tool (een beschrijving van
geaccepteerde argumenten) op basis van de geannoteerde functiehandtekening. De
validatie van de toepassing handhaaft nog steeds de limieten voor UTF-8-bytes en rijen.
Ongeldige CSV levert een foutresultaat van de tool op, geen verzonnen gegevens of een geslaagde
lege reactie. Tests controleren ook of een niet-ondersteunde protocolversie wordt afgewezen.

## MCP-servers maken en delen

### Gebruik een officiële SDK

Het [SDK-overzicht](https://modelcontextprotocol.io/docs/sdk) verwijst naar taal
implementaties en hun ondersteuningsniveaus. Begin voor een andere taal met
de huidige voorbeelden en pakketmanifesten, in plaats van Python
klassenamen te vertalen naar verzonnen API's.

Het uitvoerbare voorbeeld in deze module is in Python. Volg voor een andere taal de
bijdragehandleiding voor de SDK en controleer de gekozen release voordat je publiceert.

### Deel code en installatie-instructies

Deel een serverrepository met een licentie, vastgepinde afhankelijkheden, uitvoerbare
broncode, tests en een README. Documenteer het transport, de ondersteunde protocol
revisies, invoer/uitvoerschema's, foutgevallen, machtigingen en resourcelimieten.
Maak onderscheid tussen een lokaal stdio-proces en een externe service.

Als je een Python-pakket distribueert, volg dan de
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Gebruik de actuele `pyproject.toml` workflow en test de installatie van het gebouwde
artefact in een schone omgeving. Ga er niet van uit dat het importeren van een fictief
`mcp_tools` of `mcp_server` pakket de MCP SDK implementeert. De officiële SDK
afhankelijkheid die hier wordt gebruikt is `mcp`.

Deze oefening publiceert geen pakket, dient geen registervermelding in en implementeert geen
externe service. Publiceren vereist uw eigen pakketidentiteit, inloggegevens en beoordeling van de release.
Zet nooit inloggegevens in broncode of logboeken.

### Gebruik het bestaande MCP Registry

Het [officiële MCP-register](https://modelcontextprotocol.io/registry/about)
biedt al mogelijkheden om servermetagegevens te ontdekken. Het verwijst naar pakketten of externe
servers; het is geen host voor pakketten en ook geen register van afzonderlijke toolaanroepen.
Momenteel wordt het gedocumenteerd als preview, dus controleer het actuele schema en
[de publicatiehandleiding](https://modelcontextprotocol.io/registry/quickstart)
voordat je metagegevens indient.

Voor een communityproject kunt u overwegen de documentatie te verbeteren of een
alleen-lezencatalogus op basis van de gedocumenteerde API te bouwen. Verwar een in-memory
CRUD-demo niet met een productieregister. Publicatie en verwijdering vereisen identiteits
verificatie, autorisatie, duurzame opslag, maatregelen tegen misbruik en een
operationeel verantwoordelijke. Een vermelding in het register vervangt geen serverbeoordeling.

### Lab: ontdekken is niet hetzelfde als vertrouwen

[Ontdekken is niet hetzelfde als vertrouwen](discover-vs-trust/README.md) (45-60 min,
plus een optioneel keuzeonderdeel van 15 minuten) vergelijkt een Registry-vermelding, een Server
Card, `server/discover`, en `tools/list`. Je valideert een lokale `server.json`
tegen een vastgezet schema en de pakketmetadata ervan, zet tooldefinities vast zodat een
gewijzigde beschrijving opnieuw moet worden goedgekeurd, en houdt ontdekking gescheiden van
toestemming. De [vergelijking van extensies](discover-vs-trust/extensions-comparison.md)
geeft Skills, Server Cards en Events hun gepubliceerde levenscyclusfase.
Er wordt niets naar een echt register gepubliceerd.

## Beste praktijken voor samenwerking en delen

Houd pull requests gericht en reageer constructief op feedback tijdens reviews. Een nuttige
review controleert:

- **Duidelijkheid:** kan een andere bijdrager het voorbeeld installeren en begrijpen?
- **Correctheid:** dekken tests echt protocolgedrag en foutscenario’s?
- **Compatibiliteit:** zijn de SDK, runtime en protocolrevisie expliciet vermeld?
- **Machtigingen:** zijn gegevenstoegang, externe aanroepen en neveneffecten duidelijk?
- **Volledigheid:** zijn afhankelijkheden, beperkingen en opdrachten gedocumenteerd?

Meld beveiligingskwesties vertrouwelijk via het beveiligings
beleid. Zet geen niet-openbaar gemaakte details, tokens, privé-CSV-gegevens of gevoelige
reproductielogs in een openbare issue of PR.

## Belangrijkste inzichten

- Kies de juiste repository en volg het huidige bijdrageproces.
- Gebruik officiële SDK-API's en benoem voorbeelden uit het lesprogramma eerlijk.
- Test geslaagde bewerkingen en fouten via het echte transport.
- Deel reproduceerbaar bewijs, geen beweringen dat niet-uitgevoerde voorbeelden werken.
- Maak onderscheid tussen pakketdistributie, serverdetectie en toolaanroep.

## Controleer je begrip

1. Een server retourneert de verkeerde rijen voor een letterlijk filter. Waar zou je
   het probleem melden, en welk bewijs zou een maintainer helpen het te reproduceren?
2. Waarom is een vermelding in een register geen bewijs dat een server veilig is om uit te voeren?
3. Waarom vraagt het voorbeeld expliciet om `server/discover`?

<details>
<summary>Voorgestelde antwoorden</summary>

1. Gebruik de issue tracker van die server en vermeld de versie, een kleine niet-gevoelige
   invoer, het verwachte resultaat, het daadwerkelijke resultaat en de stappen om het probleem te reproduceren.
2. Een vermelding beschrijft een server; daarmee wordt de code niet onafhankelijk gevalideerd,
   evenmin als de machtigingen, het onderhoud of de compatibiliteit.
3. Het verzoek controleert de door de daadwerkelijke server geadverteerde versies en mogelijkheden,
   in plaats van te vertrouwen op het lokaal door de client gemaakte resultaat van de detectie.

</details>

Om te oefenen, voer de [optionele CSV-oefening](samples/python/README.md), uit en
probeer de verbetering in [Breid de tool uit](#extend-the-tool). Als je een
wijziging deelt, houd je dan aan het bijdragebeleid van het doelproject.

## Aanvullende bronnen

- [Python SDK `v2.3.0` bron](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Bijdragegids voor de Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP-communityprojecten](https://github.com/topics/model-context-protocol)

## Wat nu

Vorige: [Geavanceerde onderwerpen](../05-AdvancedTopics/README.md) |
Optionele oefening: [Lokaal CSV-voorbeeld](samples/python/README.md) |
Volgende: [Lessen uit de vroege invoering](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->