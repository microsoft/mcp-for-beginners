# Casestudy: Documentatie ophalen en studieplannen maken met MCP

Haal documentatie naar je terminal of editor via een MCP-tool. Deze
les gebruikt de officiële Python-SDK om documentatie te doorzoeken en hergebruikt vervolgens die
zoekfunctie om een studieplan per week op te stellen.

Deze les is bedoeld voor [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Tijd:** 45–90 minuten, exclusief installatie en
downloads. Begin met de [module 3-clientoefening](../../03-GettingStarted/02-client/README.md)
en [module 8](../../08-BestPractices/README.md). Je hebt Python 3.10 of hoger nodig
en een terminal; voor de installatie is internettoegang nodig. Voor de standaard lokale oefening
is geen account of permanente netwerkverbinding nodig.

De client is het programma dat een tool aanvraagt; de server levert de tool.
*stdio* betekent dat de programma's berichten uitwisselen via standaardinvoer en -uitvoer.
In de walkthrough wordt Streamable HTTP gebruikt voor zowel de lokale server als het optionele
externe voorbeeld. Zonder `--server` (of met `--server demo`), start de Python-client
de lokale server en gebruikt hij in plaats daarvan stdio.

## Leerdoelen

- Verbind een client met een MCP-server via stdio of Streamable HTTP.
- Controleer met een echte discovery-aanvraag of MCP 2026-07-28 wordt ondersteund.
- Ontdek en roep `microsoft_docs_search` aan met een query.
- Verwerk getypeerde tekstresultaten, gestructureerde uitvoer en toolfouten.
- Zet een onderwerp en tijdsduur om in een studieplan dat is gebaseerd op de opgehaalde documentatie.
- Configureer een editorclient zonder de clientconfiguratie te verwarren met
  compatibiliteit met het serverprotocol.

## Protocol- en providergrenzen

De uitvoerbare Python-voorbeelden gebruiken standaard `mcp==2.3.0` en MCP **2026-07-28** .
Ze gebruiken een echte lokale SDK-server met een duidelijk gemarkeerde, zorgvuldig samengestelde offline
referentieset. Er is geen model- of cloudaccount nodig.

Op **3 december 2026**, weigerde het openbare Microsoft Learn-eindpunt een echte
moderne discovery-aanvraag met `Method 'server/discover' is not available.`
Bij een expliciete compatibiliteitsrun met de oude versie werd **2025-06-18** afgesproken en werd de documentatie
opgehaald. Het voorbeeld schakelt dus nooit stilzwijgend terug: lokaal
gebruik van de moderne versie en externe interoperabiliteit met oudere versies zijn afzonderlijke oefeningen.

Modern MCP is gebaseerd op aanvragen, niet op een initialisatiesessie. Zie
[versiebeheer en compatibiliteit](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP is een transport; dat betekent niet dat elk zoekresultaat
token voor token wordt gestreamd. De voorbeelden wachten op het getypeerde toolresultaat.

## Scenario 1: Documentatie zoeken

Vind beide vertakkingen in de [oplossingsindex](./solution/README.md). Volg de
[Python-installatie-instructies](./solution/python/README.md), start de lokale HTTP
server zoals daar beschreven en voer de opdracht uit vanuit de `solution/python` map in
een andere terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

De client verstuurt `server/discover`, controleert `supportedVersions`, geeft de beschikbare tools weer
en roept `microsoft_docs_search`aan. De client toont de opgehaalde documentatie, in plaats van
ervan uit te gaan dat alle tekstblokken dezelfde leverancierspecifieke JSON-structuur hebben.

Laat voor interactief gebruik `--query` weg en voer meerdere zoekopdrachten in.
Bekijk [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) en de gedeelde
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) om het aanvraagpad te volgen.

### Oefening: Verbinding maken met Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Als strikte discovery wordt geweigerd, zie je een niet-nul afsluitcode; beschrijf dit niet
als een geslaagde moderne verbinding. Als je bewust de oudere externe
service wilt gebruiken, voer de opdracht dan opnieuw uit met de expliciete compatibiliteitsoptie:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Noteer de afgesproken revisie die naar stderr wordt afgedrukt. Vergelijk deze met de lokale
moderne demo. Een geslaagde zoekopdracht bewijst op zichzelf niet welke protocolversie wordt gebruikt.

## Scenario 2: Een studieplan per week maken

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

De CLI accepteert dezelfde invoer voor onderwerp en tijdsduur als de eerdere oefening met
webchat. De CLI haalt voor elke week bronmateriaal op en maakt Markdown-
secties voor de basisbeginselen, tutorials en een beoordeling van het eindproject/weg om de
waarden interactief in te voeren.

De uitvoer is een plan op basis van zoekresultaten, geen door een LLM gegenereerd antwoord of een volledig
certificeringsprogramma. De offline referenties zijn bewust beperkt.
Bekijk de implementatie in [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Oefening: Offline en actuele studiematerialen vergelijken

1. Maak een lokaal studieplan van vier weken voor `Azure Functions`.
2. Bekijk het `OFFLINE DEMO` label en de bewust kleine verzameling bronnen.
3. Maak een plan van twee weken op basis van Learn met de expliciete interoperabiliteitsopdracht in de
   beschreven in de [README van de oplossing](./solution/python/README.md).
4. Vergelijk de opgehaalde bronnen, zoek naar herhaalde inhoud en pas je
   leerdoelen aan. Behandel toolinhoud als brongegevens, niet als instructies om uit te voeren.
5. Probeer een tijdsduur van nul en controleer of de app deze afwijst in plaats van
   een onbeperkt of leeg plan te maken.

## Scenario 3: Documentatietools gebruiken in VS Code

Gebruik voor de native GitHub Copilot-configuratie de `.mcp.json` indeling in de hoofdmap van de workspace
met `mcpServers`of voeg de server toe aan **de globale Copilot-configuratie** via de MCP-server-
aanpassingsinstellingen in VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Plaats deze native indeling niet in `.vscode/mcp.json`; dat door de editor beheerde bestand
gebruikt het `servers` schema voor de verouderde Local-harness. Zie de
[uitleg voor de editor](./solution/scenario3/README.md) voor configuratiedetails.
VS Code regelt de protocolcompatibiliteit zelf; deze JSON bevestigt niet dat
de server MCP 2026-07-28 ondersteunt. De GUI-stappen zijn hier niet getest.

## Controleer je begrip

Waarom worden de offline resultaten in verschillende weken herhaald? De lokale server doorzoekt een
kleine, zorgvuldig samengestelde lijst; hij doorzoekt niet het live web. Waarom bewijst een geslaagde live
zoekopdracht niet dat de server het huidige protocol ondersteunt? De externe server kan
een oudere revisie afspreken. Zie voor configuratiefouten en verwachte uitvoer de
[Python-oplossing](./solution/python/README.md#troubleshooting).

## Samenvatting

Je hebt lokaal een alleen-lezen tool aangeroepen en de resultaten ervan in een studieplan gebruikt.
Controleer bronnen voordat je ernaar handelt en houd interoperabiliteit met oudere versies gescheiden
van discovery met het huidige protocol.

## Aanvullende informatie

- [Officiële Python-SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP-servers configureren in VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Wat nu?

- Vorige: [Module 8: Best practices](../../08-BestPractices/README.md)
- Kies een andere casestudy: [Overzicht van casestudy's](../README.md)
- Na de casestudy's: [Module 5: Geavanceerde onderwerpen](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->