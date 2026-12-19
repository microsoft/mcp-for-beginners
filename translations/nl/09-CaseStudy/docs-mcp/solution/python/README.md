# Documentatie zoeken en studieplannen met MCP

Gebruik de officiële MCP Python-SDK om documentatie te doorzoeken en een
studieplan per week op te stellen. Beide CLI-scenario's worden standaard uitgevoerd met een echte lokale
MCP-server, zonder inloggegevens of netwerktoegang na de installatie.
Dezelfde clients ondersteunen externe Streamable HTTP-eindpunten.

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze oplossing ondersteunt de [documentatiecasus](../../README.md), een
tussenliggende oefening die naar schatting 45–90 minuten duurt, exclusief installatie. Voltooi
de [introductie voor de client](../../../../03-GettingStarted/02-client/README.md)
eerst. De client vraagt om een zoekopdracht; de lokale server levert een kleine,
zorgvuldig samengestelde set referenties. De onderstaande handleiding maakt verbinding met de lokale server
via Streamable HTTP met behulp van `--server`. Zonder `--server` (of met
`--server demo`), start de client de lokale server en communiceert via
standaardinvoer en -uitvoer (stdio) in plaats daarvan.

## Vereisten en installatie

Gebruik Python 3.10 of hoger. Dit voorbeeld is getest met Python 3.13.17 en
`mcp==2.3.0`. Vanuit deze map:

```shell
python -m venv .venv
```

Activeer de omgeving:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Er is geen Azure OpenAI-model, Azure-inloggegevens of betaalde implementatie vereist.

## Start de offline server

Start vanuit deze map de demo op loopback in een geactiveerde terminal:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Laat het tijdens de oefeningen draaien en voer de onderstaande clientopdrachten uit in een
tweede geactiveerde terminal in dezelfde map. Stop de server met Ctrl+C
wanneer je klaar bent. Loopback accepteert alleen verbindingen vanaf je eigen machine; deze demo
heeft geen authenticatie en is geen productieomgeving.

## Scenario 1: Documentatie zoeken

Voer een interactieve zoekopdracht uit:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Voer in `Azure Functions`, `Key Vault`, of `MCP`; voer in `exit` of `quit` om te stoppen.
Voor één reproduceerbare query:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

De `demo_server.py` server biedt de `microsoft_docs_search` tool via
`MCPServer`. Het doorzoekt een kleine, zorgvuldig samengestelde referentieset en labelt
elk antwoord `OFFLINE DEMO`; het doet niet alsof het actuele Learn-inhoud ophaalt.
Een niet-overeenkomend onderwerp levert expliciet het bericht "Geen lokale referenties komen overeen" op.
Verwacht bij de opdracht voor één query `MCP 2026-07-28: server discovery verified.`
en een `OFFLINE DEMO` resultaat met de URL van het overzicht van Azure Functions.

## Scenario 2: Genereer een studieplan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Laat de argumenten weg om het onderwerp en de duur interactief in te voeren. De duur is
beperkt tot 1-12 weken om externe verzoeken te begrenzen. De client zoekt naar
basisprincipes in week 1, tutorials in tussenliggende weken en een project/beoordeling in
de laatste week. Een plan van één week begint met basisprincipes.

De uitvoer bevat één sectie per week en de documentatie-inhoud van de tool,
inclusief eventuele bron-URL's. Dit is een deterministisch, op zoeken gebaseerd plan, **geen**
door een LLM gegenereerd antwoord of een geverifieerde certificeringssyllabus. Resultaten kunnen elkaar overlappen
tussen weken; de offline demo bevat bewust slechts enkele verwijzingen. Bekijk
de bronnen en pas de oefeningen aan je leerdoelen aan.
Controleer bij de bovenstaande opdracht op `# Study plan: Azure Functions` en secties
`## Week 1` tot en met `## Week 4`. Een waarde van nul weken wordt afgewezen voordat er verbinding wordt gemaakt.

## Probleemoplossing

- **`No module named mcp`:** Activeer de virtuele omgeving en voer de
  installatieopdrachten hierboven opnieuw uit met hetzelfde `python` uitvoerbare bestand.
- **Activering wordt geblokkeerd in PowerShell:** Voer de
  interpreter van de virtuele omgeving rechtstreeks uit met `-m pip` voor de installatie en voor zowel de server-
  als de clientopdrachten hierboven, waarbij je `python` vervangt door `.\.venv\Scripts\python.exe`.
- **Geen lokale verwijzingen komen overeen met:** Probeer `Azure Functions`, `Key Vault`, of `MCP`.
  De offlinedemo zoekt niet naar willekeurige onderwerpen.
- **Detectie op afstand mislukt:** Controleer de URL en de ondersteunde revisie van de provider.
  Gebruik alleen `--legacy-server` doelbewust voor een ouder endpoint; dit bewijst geen
  ondersteuning van het huidige protocol.
- **De zoekfunctie ontbreekt:** Controleer of de geselecteerde server
  `microsoft_docs_search`beschikbaar stelt; niet elke MCP-server biedt deze tool.
- **Lokale stdio-detectie loopt vast:** Op Windows met Python 3.13.14 en
  `mcp==2.3.0`liep de standaarddemo vast tijdens `server/discover` in één
  omgeving. Instellen van `$env:PYTHONUNBUFFERED = "1"` in PowerShell maakte het mogelijk
  dat sommige stdio-aanroepen in die omgeving slaagden, maar niet elke
  time-out. Gebruik de [HTTP-server op de loopback-interface](#start-the-offline-server) in plaats daarvan
  als een aanroep nog steeds mislukt. Resultaten kunnen verschillen bij andere configuraties.

## Moderne externe servers

Selecteer je eigen moderne endpoint met `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

De [offline server](#start-the-offline-server) hierboven is één voorbeeld. Houd deze
gebonden aan loopback; deze heeft geen authenticatie.

De client gebruikt **MCP 2026-07-28** expliciet. Het verzendt `server/discover`,
valideert de door de server opgegeven `supportedVersions`, neemt dat resultaat over, somt tools op en
roept vervolgens aan `microsoft_docs_search`. Alleen de SDK-datummodus kan de ontdekking vooraf lokaal initiëren
dus de expliciete `send_discover` is belangrijk bij het controleren van een server.
Er is geen moderne `initialize` handshake. De SDK levert metadata per verzoek
en HTTP-routeringsheaders, waaronder `Mcp-Method` en `Mcp-Name` voor toolaanroepen.

Een afgewezen discovery mislukt met een niet-nul procesafsluitstatus. De client wordt nooit
automatisch teruggeschakeld. Tekstinhoud wordt niet als JSON beschouwd; alleen gestructureerde
resultaten worden geserialiseerd, en toolfouten, lege resultaten en niet-ondersteunde niet-tekstuele
inhoud mislukken expliciet in plaats van een succesvol studieplan op te leveren.

## Microsoft Learn: Expliciete interoperabiliteit met oudere systemen

Op **3 december 2026**, een echt SDK-verzoek aan
`https://learn.microsoft.com/api/mcp` retourneerde
`Method 'server/discover' is not available.` Live zoeken en een plan voor twee weken
slaagden alleen met expliciete interoperabiliteit met oudere versies, waarbij werd onderhandeld over **2025-06-18**.
Dat is geen bewijs dat de externe service MCP 2026-07-28 ondersteunt.

De [wire-observaties van 5 december](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
behouden de moderne fout in discovery en een afzonderlijke legacy-handshakecatalogus/vermelding
Ze hebben opnieuw 2025-06-18 waargenomen, zonder een tool aan te roepen. Deze gedateerde
opnamen vormen een aanvulling op, en geen vervanging van, de waarneming van 3 december.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Dit zijn alleen-lezen netwerkoproepen. `--legacy-server` de daadwerkelijk onderhandelde
revisie naar stderr afdrukt en een expliciet geselecteerd eindpunt vereist. Gebruik dit alleen wanneer
je een oudere externe server wilt testen, niet om moderne ondersteuning te certificeren.
Verwijder de vlag wanneer de provider een upgrade uitvoert en voer de strikte detectiecontrole opnieuw uit.
Voor deze Learn-query's is geen API-sleutel of Azure-account nodig.

## Reproduceerbare offlinevalidatie

Voer vanuit de hoofdmap van de repository, nadat u de vereisten voor dit voorbeeld hebt geïnstalleerd:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

De tests starten daadwerkelijke `MCPServer` instanties, gebruiken de geïnstalleerde `Client`, en
injecteren uitsluitend uitvoer van de documentatieprovider. HTTP-tests controleren verzoeken die daadwerkelijk
via loopback zijn verzonden: ontdekking, tools weergeven/aanroepen, versiegegevens,
`Mcp-Method`, `Mcp-Name`, en de afwezigheid van een initialisatiehandshake of sessieheader
Ze testen ook de CLI-subprocessen, de standaardinstelling voor stdio, wekelijkse
inhoud, invoerlimieten en foutpropagatie. Ze maken geen verbinding met clouddiensten.

De offline tests stellen niet vast dat VS Code, geauthenticeerde providers of
cloudimplementaties van derden de doelrevisie ondersteunen.

## Scenario 3: Documentatie in de editor

Raadpleeg voor de native Copilot-configuratie het `mcpServers` voorbeeld in de
[rondleiding in de editor](../scenario3/README.md). Het bijbehorende
[configuratiebestand](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) maakt gebruik van het door de editor beheerde `servers`
formaat alleen voor compatibiliteit met bestaande Local-harnassen; gebruik dit niet als native
werkruimteroot `.mcp.json`. VS Code regelt zelf de protocolcompatibiliteit, dus
de configuratie op zichzelf bevestigt niet dat de doelrevisie wordt ondersteund.

## Bronnen

- [Officiële Python SDK op v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Clientimplementatie](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementatie van sessiedetectie](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP-versiebeheer voor 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)

## Wat nu?

Ga terug naar de [casestudy](../../README.md#check-your-understanding) om
lokale en externe zoekopdrachten te vergelijken, of probeer de optionele [VS Code-branch](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->