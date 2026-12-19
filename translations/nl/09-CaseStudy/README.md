# MCP in actie: praktijkvoorbeelden

[![MCP in actie: praktijkvoorbeelden](../../../translated_images/nl/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Het Model Context Protocol (MCP) verandert de manier waarop AI-toepassingen omgaan met gegevens, tools en services. In dit onderdeel worden praktijkvoorbeelden gepresenteerd die laten zien hoe MCP in uiteenlopende bedrijfsscenario's wordt toegepast.

## Overzicht

In dit onderdeel vind je concrete voorbeelden van MCP-implementaties en zie je hoe organisaties dit protocol inzetten om complexe zakelijke uitdagingen op te lossen. Aan de hand van deze praktijkvoorbeelden krijg je inzicht in de veelzijdigheid, schaalbaarheid en praktische voordelen van MCP in de praktijk.

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Externe servers kunnen een andere revisie ondersteunen; controleer hun compatibiliteit
voordat je verbinding maakt. Het lokale documentatievoorbeeld ondersteunt de beoogde revisie.

## Je route langs de praktijkvoorbeelden

Na [module 8](../08-BestPractices/README.md)begin je met de
[documentatiecasus](./docs-mcp/README.md): de offline oefening vereist Python
maar geen cloudaccount. Kies daarna een casus die je interesseert. De andere casussen
zijn voornamelijk ontwerpverkenningen; voor de optionele live-workflows zijn
externe services nodig, waaraan kosten verbonden kunnen zijn.

| Casus | Wat je gaat oefenen | Niveau en duur |
|---|---|---|
| [Documentatie ophalen](./docs-mcp/README.md) | Voer een lokale client uit en vergelijk offline resultaten met live documentatie. | Gemiddeld, 45–90 minuten |
| [Reisagenten](./travelagentsample.md) | Volg een aanvraag door een toepassing en MCP-tools. | Gemiddeld, 20–40 minuten |
| [Azure DevOps en YouTube](./UpdateADOItemsFromYT.md) | Ontwerp een goedgekeurde update waarbij de revisie wordt gecontroleerd. | Gemiddeld, 20–40 minuten |
| [API Management](./apimsample.md) | Stel een REST-bewerking beschikbaar als tool en denk na over toegangsbeheer. | Gemiddeld, 20–40 minuten |
| [Publiceren op sociale media](./publora-social-publishing.md) | Ontwerp beveiligingsmaatregelen voor een tool die externe gegevens wijzigt. | Gemiddeld, 20–40 minuten |
| [GitHub MCP-directory](#7-github-mcp-registry--accelerating-agentic-integration) | Beoordeel een integratie voordat je deze vertrouwt. | Gemiddeld, 20–40 minuten |

Bij de tijdsinschattingen zijn installatie, downloads, accountconfiguratie en het
inrichten van cloudresources niet inbegrepen. De index is bedoeld voor navigatie en is geen extra les met tijdsduur.
Voltooi voordat je begint de basisoefeningen voor server en client in
[module 3](../03-GettingStarted/README.md) en bekijk
[beveiliging](../02-Security/README.md). Een MCP- *host* is de toepassing die
een MCP-client gebruikt om met een server te communiceren; een *tool* is een bewerking die een
server beschikbaar stelt. Zie [kernbegrippen](../01-CoreConcepts/README.md) voor een opfrisser.

## Belangrijkste leerdoelen

Door deze praktijkvoorbeelden te verkennen, ga je:

- begrijpen hoe MCP kan worden toegepast om specifieke zakelijke problemen op te lossen
- kennismaken met verschillende integratiepatronen en architectuurbenaderingen
- best practices herkennen voor de implementatie van MCP in bedrijfsomgevingen
- inzicht krijgen in uitdagingen en oplossingen bij implementaties in de praktijk
- mogelijkheden herkennen om vergelijkbare patronen in je eigen projecten toe te passen

## Uitgelichte praktijkvoorbeelden

### 1. [Azure AI-reisagenten – referentie-implementatie](./travelagentsample.md)

Volg een reisaanvraag via een toepassingsorkestrator en afzonderlijk
gehoste MCP-tools. De orkestrator coördineert de agents; MCP verzorgt de
grens tussen client en server voor tools.

### 2. [Azure DevOps-items bijwerken met YouTube-gegevens](./UpdateADOItemsFromYT.md)

Plan een goedgekeurde update van een Azure DevOps-werkitem op basis van het
aantal YouTube-weergaven. Controleer de bron, telling, tijdstempel en revisie van het item voordat je iets schrijft.

### 3. [Documentatie in realtime ophalen met MCP](./docs-mcp/README.md)

Voer een Python-client uit tegen een lokale, zorgvuldig samengestelde documentatieserver. Vergelijk desgewenst
het resultaat met een live zoekopdracht in Microsoft Learn, met expliciete
compatibiliteit met oudere versies.

### 4. [Interactieve studieplangenerator met MCP](./docs-mcp/README.md)

Voer in dezelfde documentatiecasus een onderwerp en tijdsduur in om wekelijkse
onderdelen samen te stellen op basis van zoekresultaten. De uitvoer is geen door een LLM gegenereerd antwoord en ook geen
geverifieerd certificeringsprogramma.

### 5. [Documentatie in de editor met een MCP-server in VS Code](./docs-mcp/README.md)

Dezelfde documentatiecasus bevat een optionele rondleiding in VS Code. Configureer
de externe server, voer een alleen-lezen zoekopdracht uit en controleer de bronnen.

### 6. [Een APIM MCP-server maken](./apimsample.md)

Kies een API-bewerking die je als tool beschikbaar wilt stellen en denk na over toegangsbeheer.
In een optionele rondleiding wordt Azure API Management gebruikt (APIM), waaraan kosten verbonden kunnen zijn.

### 7. [GitHub MCP Registry — Agentische integratie versnellen](https://github.com/mcp)

De GitHub MCP-directory helpt je serverintegraties te vinden.

#### Overzicht
Servers verbinden toepassingen met externe tools en gegevens. Een directory kan helpen
om kandidaten te vinden, maar stelt hun veiligheid of compatibiliteit niet vast.

#### Probleemstelling
Servers verschillen in uitgever, machtigingen, kwaliteit en ondersteunde protocolversie.
Een onbekende integratie moet worden beoordeeld voordat je er verbinding mee maakt.

#### Oplossingsarchitectuur
Bekijk de vermelding, de bron van de uitgever en de installatie-instructies. Controleer
de gevraagde machtigingen en de compatibiliteit met je client voordat je verbinding maakt.

#### Mogelijke voordelen
Vermeldingen kunnen het makkelijker maken om configuratiegegevens te vinden. Ze zijn
een startpunt voor beoordeling, geen aanbevelingen.

#### Strategische waarde
Noteer welke versie en machtigingen je hebt beoordeeld, zodat iemand anders
de beoordeling kan herhalen.

#### Probeer het: beoordeel een vermelding

Open de [GitHub MCP-directory](https://github.com/mcp), kies één vermelding,
en noteer de uitgever, de bronrepository, de gevraagde machtigingen en de
gedocumenteerde protocolversie. Installeer niets voor deze oefening. Als een van
deze gegevens ontbreekt, noteer dan dat deze onbekend is en bekijk de documentatie van de uitgever
voordat je verbinding maakt. Een vermelding in een directory helpt bij het ontdekken, maar is geen
bewijs dat een server veilig is of een bepaalde protocolrevisie ondersteunt.

### 8. [Publiceren op sociale netwerken vanuit een agent](./publora-social-publishing.md)

In deze praktijkcasus wordt een **externe MCP-server met schrijfmogelijkheden** besproken — een server waarvan de tools
externe acties kunnen uitvoeren — aan de hand van publiceren op sociale media. De casus
bespreekt een concept, menselijke goedkeuring en planning zonder dat er echt iets hoeft te worden geplaatst.

Denk na over autorisatie, menselijke goedkeuring, veilig opnieuw proberen en geïsoleerd testen.
Toolannotaties zijn aanwijzingen, geen afdwinging van machtigingen.

## Conclusie

Deze casussen laten verschillende toepassingen van MCP zien: documentatie lezen,
bestaande API's verbinden en werkzaamheden coördineren die externe gegevens kunnen wijzigen. Gebruik de
patronen als startpunt, niet als certificering van productiegereedheid.
Controleer de gekozen protocolrevisie, SDK, het gedrag van de provider en de autorisatie
in de omgeving waarin je elke integratie wilt uitvoeren.

## Aanvullende bronnen

- [GitHub-repository voor Azure AI-reisagenten](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP-tool](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP-tool](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP-server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — Agentische integratie versnellen](https://github.com/mcp)
- [Voorbeelden uit de MCP-community](https://github.com/microsoft/mcp)

## Test je begrip

Kies één casus en leg uit welke toepassing het werk coördineert, welke
bewerking een MCP-tool is en welke machtiging de tool nodig heeft. In
de documentatiecasus roept de Python-client bijvoorbeeld een alleen-lezen zoektool aan; de
server coördineert geen studieplan.

## Wat volgt hierna

- Vorige: [Module 8: Best practices](../08-BestPractices/README.md)
- Beginnen: [Documentatie ophalen](./docs-mcp/README.md)
- Na de praktijkvoorbeelden: [Module 5: Geavanceerde onderwerpen](../05-AdvancedTopics/README.md)
- Optioneel later practicum: [Module 10: AI-workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->