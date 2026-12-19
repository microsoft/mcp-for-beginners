# Een server gebruiken met Microsoft Foundry Toolkit voor Visual Studio Code

Deze les is gebaseerd op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner; optioneel. **Geschatte duur:** 45–90 minuten, exclusief
de installatie. **Vereiste voorkennis:** [Je eerste server](../01-first-server/README.md).

**Optioneel leerpad:** Ga vanaf [je eerste server](../01-first-server/README.md);
en keer daarna terug naar [het leerpad](../README.md#your-learning-path).

Wanneer je een AI-agent bouwt, gaat het niet alleen om het genereren van slimme antwoorden; je wilt je agent ook acties laten uitvoeren. Daar komt het Model Context Protocol (MCP) van pas. Met MCP kunnen agents op een consistente manier externe tools en services gebruiken. Je kunt het zien als het aansluiten van je agent op een gereedschapskist die hij *daadwerkelijk* kan gebruiken.
Dit is alleen een vergelijking, geen verwijzing naar het Microsoft Foundry Toolbox-product; zie
[Toolkit versus Toolbox versus bridge](#toolkit-vs-toolbox-vs-bridge).

Stel dat je een agent verbindt met je calculator-MCP-server. Plotseling kan je agent berekeningen uitvoeren door simpelweg een prompt te ontvangen, zoals ‘Wat is 47 keer 89?’ — zonder logica hard te coderen of aangepaste API's te bouwen.

## Overzicht

In deze les leer je hoe je een calculator-MCP-server verbindt met een agent met
[Microsoft Foundry Toolkit voor Visual Studio Code](https://aka.ms/AIToolkit),
zodat je agent berekeningen in natuurlijke taal kan uitvoeren.

Microsoft Foundry Toolkit stroomlijnt de ontwikkeling en het testen van generatieve
AI-toepassingen met lokaal gehoste en in de cloud gehoste modellen.

*Opmerking*: Toolkit ondersteunt momenteel Python- en TypeScript-sjablonen voor MCP.

## Toolkit versus Toolbox versus bridge

Drie vergelijkbare namen betekenen verschillende dingen
([woordenlijst](../../00-Introduction/glossary.md#foundry-toolkit)).

| Naam | Wat het is | Wanneer je het gebruikt | Meer informatie |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Een VS Code-extensie die in deze les wordt gebruikt | Je ontwikkelt agents en MCP-servers in je editor | [Overzicht van Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Een beheerd MCP-eindpunt in een Foundry-project voor veel tools: MCP-servers, OpenAPI, A2A, zoeken op het web en meer | Meerdere agents hebben één beheerd eindpunt nodig; Azure vereist (betaalde resources) | [Overzicht van Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Een patroon uit de cursus: je hostcode biedt MCP-tools aan een Foundry-agent aan als functietools | Je wilt dat je code elke aanroep goedkeurt en uitvoert | [Les 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) en [functieaanroepen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit kan startcode voor een toolbox genereren. Een Toolbox-tool met de markering
`require_approval=always` blokkeert niet `tools/call`, dus de code van je agent moet
[het eerst aan de gebruiker vragen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protocolopmerking:** De compatibiliteit van Toolbox met MCP 2026-07-28 is niet
> getest; deze cursus doet geen uitspraak over compatibiliteit. Volg dit in
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Leerdoelen

Aan het einde van deze les kun je:

- Een MCP-server gebruiken met Microsoft Foundry Toolkit.
- Een agentconfiguratie instellen zodat deze tools van de MCP-server kan vinden en gebruiken.
- MCP-tools gebruiken via natuurlijke taal.

## Aanpak

Zo pakken we dit op hoofdlijnen aan:

- Een agent maken en de systeemprompt definiëren.
- Een MCP-server met calculator-tools maken.
- Agent Builder verbinden met de MCP-server.
- De toolaanroep van de agent testen via natuurlijke taal.

Mooi, nu we de workflow begrijpen, gaan we een AI-agent instellen die externe tools via MCP gebruikt en zo zijn mogelijkheden uitbreiden!

## Vereisten

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit voor Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 en een Microsoft Foundry-project met een modelimplementatie.
  Aan modelaanvragen kunnen kosten verbonden zijn.

## Oefening: een server gebruiken

In deze oefening bouw en voer je een AI-agent uit en breid je deze uit met tools van
een MCP-server in Visual Studio Code met Microsoft Foundry Toolkit.

### -0- Voorbereiding: een Microsoft Foundry GPT-5.1-implementatie toevoegen

Maak een Microsoft Foundry-resource, implementeer **GPT-5.1**, en voeg de implementatie toe
aan **My Models**. Bekijk het
[schema voor modeluitfasering](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
wanneer je een implementatie kiest.

1. Open **Microsoft Foundry Toolkit** vanuit de **Activiteitenbalk**.
1. Selecteer in de sectie **Catalogus** de optie **Modellen** om de **Modelcatalogus**. te openen. Als je **Modellen** selecteert, wordt de **Modelcatalogus** op een nieuw editortabblad geopend.
1. Maak verbinding met je Microsoft Foundry-project en selecteer de **GPT-5.1** implementatie.
1. Klik op **+ Toevoegen** om de implementatie toe te voegen aan je lijst **My Models** .
1. Controleer in de **Activiteitenbalk**, of de implementatie in de lijst verschijnt.

### -1- Een agent maken

Met de **Agent (Prompt) Builder** kun je je eigen AI-agents maken en aanpassen. In dit onderdeel maak je een nieuwe agent en wijs je een model toe om het gesprek aan te sturen.

1. Open **Microsoft Foundry Toolkit** vanuit de **Activiteitenbalk**.
1. Selecteer in de sectie **Tools** de optie **Agent (Prompt) Builder**. Als je **Agent (Prompt) Builder** selecteert, wordt de **Agent (Prompt) Builder** op een nieuw editortabblad geopend.
1. Klik op de knop **+ New Agent** . De extensie start een installatiewizard via het **Opdrachtpalet**.
1. Voer de naam **Calculator Agent** in en druk op **Enter**.
1. Selecteer in de **Agent (Prompt) Builder**, je **GPT-5.1** Foundry-implementatie.

### -2- Een systeemprompt voor de agent maken

Nu de basis voor de agent is gemaakt, is het tijd om zijn persoonlijkheid en doel te definiëren. In dit onderdeel gebruik je de functie **Generate system prompt** om het beoogde gedrag van de agent te beschrijven — in dit geval dat van een calculator-agent — en laat je het model de systeemprompt voor je schrijven.

1. Klik in de sectie **Prompts** op de knop **Generate system prompt** . Deze knop opent de prompt builder, die AI gebruikt om een systeemprompt voor de agent te genereren.
1. Voer in het venster **Generate a prompt** het volgende in: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Klik op de knop **Generate** . Er verschijnt rechtsonder een melding dat de systeemprompt wordt gegenereerd. Zodra het genereren van de prompt is voltooid, verschijnt de prompt in het veld **System prompt** van de **Agent (Prompt) Builder**.
1. Controleer de **System prompt** en pas deze zo nodig aan.

### -3- Een MCP-server maken

Nu je de systeemprompt van je agent hebt gedefinieerd — die zijn gedrag en antwoorden stuurt — is het tijd om de agent praktische mogelijkheden te geven. In dit onderdeel maak je een calculator-MCP-server met tools voor optellen, aftrekken, vermenigvuldigen en delen. Deze server stelt je agent in staat om berekeningen in realtime uit te voeren als reactie op prompts in natuurlijke taal.

![Schermafbeelding van het onderste gedeelte van de interface van Calculator Agent in Microsoft Foundry Toolkit voor Visual Studio Code.](../../../../translated_images/nl/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit bevat sjablonen voor het maken van MCP-servers. We
gebruiken het Python-sjabloon voor de calculator-MCP-server.

Houd de server voor deze lokale oefening gebonden aan loopback. Verzend geen gevoelige
gegevens in prompts en deel geen referenties; de modelprovider ontvangt de prompts.

*Opmerking*: Toolkit ondersteunt momenteel Python- en TypeScript-sjablonen voor MCP.

1. Klik in de sectie **Tools** van de **Agent (Prompt) Builder**, op de knop **+ MCP Server** . De extensie start een installatiewizard via het **Opdrachtpalet**.
1. Selecteer **+ Add Server**.
1. Selecteer **Create a New MCP Server**.
1. Selecteer **python-weather** als sjabloon.
1. Selecteer **Default folder** om de MCP-serversjabloon op te slaan.
1. Voer de volgende naam voor de server in: **Calculator**
1. Er wordt een nieuw Visual Studio Code-venster geopend. Selecteer **Yes, I trust the authors**.
1. Maak met de terminal (**Terminal** > **New Terminal**)een virtuele omgeving aan: `python -m venv .venv`
1. Activeer de virtuele omgeving met de terminal:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Open **pyproject.toml** en controleer of de `mcp` afhankelijkheid is vastgezet op de 2.x Python SDK die in deze les wordt gebruikt: `"mcp[cli]>=2.3.0,<3"`.
1. Installeer de afhankelijkheden met de terminal: `pip install -e .[dev]`
1. Vouw in de weergave **Explorer** van de **Activiteitenbalk**, de map **src** uit en selecteer **server.py** om het bestand in de editor te openen.
1. Vervang de code in het bestand **server.py** door het volgende en sla het op:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Open **src/\_\_init\_\_.py**. In mcp 2.x worden `host` en `port` doorgegeven aan `server.run()` in plaats van ingesteld op `server.settings`. Als de sjabloon `server.settings.port = port` en `server.settings.host = "127.0.0.1"`bevat, verwijder dan die twee regels en wijzig de `server.run(...)` aanroep in dezelfde vertakking, zodat de server het Streamable HTTP-transport (eindpunt `/mcp`) gebruikt in plaats van het verouderde SSE-transport:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Open **.aitk/mcp.json**. Als de serververmelding `"type": "sse"` gebruikt met een URL die eindigt op `/sse`, wijzig deze dan zodat Agent Builder verbinding maakt met het Streamable HTTP-eindpunt (behoud de servernaam en poort die door de sjabloon zijn gegenereerd):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- De agent uitvoeren met de calculator-MCP-server

Nu je agent tools heeft, is het tijd om ze te gebruiken! In dit onderdeel dien je prompts in bij de agent om te testen en te controleren of de agent de juiste tool van de calculator-MCP-server gebruikt.

![Schermafbeelding van Calculator Agent die calculator-MCP-tools aanroept in Microsoft Foundry Toolkit.](../../../../translated_images/nl/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Je voert de calculator-MCP-server uit op je lokale computer. De **Agent
Builder** bevat een MCP-client die er verbinding mee maakt.

1. Druk op `F5` om het MCP-serverdebuggen te starten. De **Agent (Prompt) Builder** wordt geopend op een nieuw editortabblad. De status van de server is zichtbaar in de terminal.
1. Voer in het veld **User prompt** van de **Agent (Prompt) Builder**, de volgende prompt in: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Klik op de knop **Run** om het antwoord van de agent te genereren.
1. Controleer de uitvoer van de agent. Het juiste rekenresultaat is **$55**.
1. Controleer de details van de toolaanroepen. Het model kan andere tools kiezen of
   antwoorden zonder een tool te gebruiken. Een uitvoering met tools kan deze stappen volgen:
    - De agent selecteert de tools **multiply** en **subtract** .
    - De bijbehorende waarden `a` en `b` worden toegewezen aan de tool **multiply** .
    - De bijbehorende waarden `a` en `b` worden toegewezen aan de tool **subtract** .
    - Het antwoord van elke tool wordt weergegeven in de bijbehorende **Tool Response**.
    - De uiteindelijke uitvoer van het model wordt weergegeven in de laatste **Model Response**.
1. Dien extra prompts in om de agent verder te testen. Je kunt de bestaande prompt wijzigen in het veld **User prompt** door in het veld te klikken en de bestaande prompt te vervangen.
1. Wanneer je klaar bent met het testen van de agent, kun je de server stoppen via de **terminal** door **CTRL/CMD+C** in te voeren.

## Problemen oplossen

Als de installatie van afhankelijkheden mislukt, controleer dan de Python-versie en de uitvoer van de
terminal en probeer het daarna opnieuw met de virtuele omgeving geactiveerd. Als de agent
geen verbinding kan maken, controleer dan de gegenereerde poort en de uitvoer van de serverterminal.

## Opdracht

Voeg een extra toolvermelding toe aan je bestand **server.py** (bijvoorbeeld: de vierkantswortel van een getal retourneren) (: retourneer de vierkantswortel van een getal). Dien extra prompts in waarvoor de agent je nieuwe tool moet gebruiken (of bestaande tools). Vergeet niet de server opnieuw te starten om nieuw toegevoegde tools te laden.

## Oplossing

[Oplossing](./solution/README.md)

## Belangrijkste punten

Dit zijn de belangrijkste punten uit dit hoofdstuk:

- Microsoft Foundry Toolkit kan MCP-servers en hun tools gebruiken.
- Je kunt nieuwe tools toevoegen aan MCP-servers, zodat de mogelijkheden van de agent meegroeien met veranderende vereisten.
- Microsoft Foundry Toolkit bevat sjablonen voor MCP-servers waarmee je aangepaste tools kunt maken.

## Controleer je begrip

Wat moet je doen nadat je een tool aan een actieve server hebt toegevoegd? Start de
server opnieuw en controleer daarna of de host de nieuwe tool ontdekt en aanroept.

## Aanvullende informatie

- [Documentatie van Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Wat nu?

Ga terug naar [het leerpad](../README.md#your-learning-path) om verder te gaan met de
kernlessen en beveiligingsfase.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->