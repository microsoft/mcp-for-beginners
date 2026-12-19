# MCP-server met stdio-transport

Deze les is gebaseerd op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner. **Geschatte tijd:** 45–90 minuten, exclusief installatie.
**Vereiste voorkennis:** [Je eerste server](../01-first-server/README.md).

**Route:** [Vorige: VS Code](../04-vscode/README.md) |
[Volgende: Streamable HTTP](../06-http-streaming/README.md).

Gebruik **stdio** wanneer een client een lokaal serverproces start. Gebruik
**Streamable HTTP** voor een afzonderlijk gehoste server, met authenticatie
en HTTP-beveiligingsmaatregelen. Geen van beide transports is per definitie veiliger
of sneller; kies op basis van de grens van je implementatie.

Het stdio-transport verstuurt MCP-berichten via de standaardinvoer en -uitvoer
van het onderliggende proces. Het verouderde HTTP+SSE-transport is afgeschaft; dat betekent niet dat
SSE-reacties binnen het huidige Streamable HTTP zijn afgeschaft.

## Overzicht

Deze les behandelt hoe je MCP-servers bouwt en gebruikt met het stdio-transport.

## Leerdoelen

Na afloop van deze les kun je:

- Een MCP-server bouwen met het stdio-transport.
- Een MCP-server debuggen met de Inspector.
- Een MCP-server gebruiken met Visual Studio Code.
- stdio kiezen voor een lokaal proces dat door een client wordt beheerd, en HTTP voor een gehoste server.


## stdio-transport - werking

Het stdio-transport is een van de twee standaardtransports in de MCP-specificatie
`2026-07-28`. Zo werkt het:

- **Eenvoudige communicatie**: De server leest JSON-RPC-berichten van de standaardinvoer (`stdin`) en stuurt berichten naar de standaarduitvoer (`stdout`).
- **Procesgebaseerd**: De client start de MCP-server als een subprocess.
- **Berichtindeling**: Berichten zijn afzonderlijke JSON-RPC-aanvragen, meldingen of reacties, gescheiden door nieuwe regels.
- **Logboekregistratie**: De server MAG UTF-8-tekenreeksen naar de standaardfoutuitvoer schrijven (`stderr`) voor logboekregistratie.

### Belangrijke vereisten:
- Berichten MOETEN door nieuwe regels worden gescheiden en MOGEN GEEN ingebedde nieuwe regels bevatten
- De server MAG niets schrijven naar `stdout` dat geen geldig MCP-bericht is
- De client MAG niets schrijven naar de `stdin` van de server dat geen geldig MCP-bericht is

### TypeScript

Het [TypeScript-voorbeeld](#typescript-stdio-server-example) gebruikt de moderne
serve-invoer in plaats van een verouderde handshakeverbinding.

### Python

Het [Python-lab](#step-1-create-a-basic-stdio-server) maakt een `MCPServer`
(genaamd `FastMCP` in SDK 1.x), registreert tools met decorators en start het
stdio-transport met `server.run(transport="stdio")`.

### .NET

Dit fragment configureert het transport; het volledige voorbeeld hieronder
definieert ook de `Tools` klasse.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

In tegenstelling tot servers die het verouderde HTTP+SSE-transport gebruiken, doen stdio-servers het volgende:

- Hebben geen configuratie van een webserver of HTTP-eindpunten nodig
- Worden door de client als subprocesses gestart
- Communiceren via stdin/en stdout-streams
- Zijn eenvoudiger te implementeren en debuggen

## Oefening: een stdio-server maken

Bij het maken van onze server moeten we rekening houden met twee dingen:

- De client start de server als subprocess en communiceert ermee via stdin/en stdout, dus er zijn geen webserver of HTTP-eindpunten nodig.
- stdout is gereserveerd voor JSON-RPC-berichten; alle logboekregistratie moet dus naar stderr.

## Lab: een eenvoudige MCP-stdio-server maken

Maak in dit lab een lokale stdio-server met tools die een MCP-client kan aanroepen.

### Vereisten

- Python 3.10 of hoger
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Basiskennis van asynchroon programmeren

## Belangrijkste verschillen met de verouderde SSE-aanpak

Met de verouderde aanpak bedoelen we hier het verouderde HTTP+SSE-transport, niet de
SSE-reactie-indeling die door Streamable HTTP wordt gebruikt.

**stdio-transport (Huidige standaard):**

- Eenvoudig subprocessmodel - de client start de server als onderliggend proces
- Communicatie via stdin/en stdout met JSON-RPC-berichten
- Geen configuratie van een HTTP-server vereist
- Geen netwerklistener voor het lokale serverproces
- Eenvoudiger debuggen en ontwikkelen

**HTTP+SSE-transport** (afgeschaft sinds
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- HTTP-server met SSE-eindpunten vereist
- Complexere configuratie met webserverinfrastructuur
- Extra beveiligingsoverwegingen voor HTTP-eindpunten
- Voor webscenario's vervangen door Streamable HTTP

### Een server maken met het stdio-transport

Voor het maken van onze stdio-server moeten we:

1. **De vereiste bibliotheken importeren** - We hebben de MCP-servercomponenten en het stdio-transport nodig
2. **Een serverinstantie maken** - Definieer de server met de bijbehorende mogelijkheden
3. **Tools definiëren** - Voeg de functionaliteit toe die we beschikbaar willen maken
4. **Het transport instellen** - Configureer stdio-communicatie
5. **De server uitvoeren** - Start de server en verwerk berichten

Laten we dit stap voor stap opbouwen:

### Stap 1: Een eenvoudige stdio-server maken

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Stap 2: Meer tools toevoegen

Voeg deze functies toe aan `server.py` vóór het `if __name__ == "__main__"`
blok. Anders start de server voordat ze zijn geregistreerd.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Stap 3: De server uitvoeren

Sla de code op als `server.py` en voer deze uit vanaf de opdrachtregel:

```bash
python server.py
```

De server start en wacht op invoer via stdin. De communicatie verloopt met JSON-RPC-berichten via het stdio-transport.

### Stap 4: Testen met de Inspector

Je kunt je server testen met de MCP Inspector:

1. Start de Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Selecteer het **moderne** protocoltijdperk en maak verbinding met je server
3. Test de tools die je hebt gemaakt

## Je stdio-server debuggen

### De MCP Inspector gebruiken

De MCP Inspector is een handig hulpmiddel voor het debuggen en testen van MCP-servers. Zo gebruik je hem met je stdio-server:

1. **Voer de Inspector uit**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Selecteer de moderne protocolmodus en maak verbinding**, en test vervolgens je server:
   - Bekijk de servermogelijkheden
   - Test tools met verschillende parameters
   - Houd JSON-RPC-berichten in de gaten
   - Los verbindingsproblemen op

Als je npm-register geen Inspector 2.18.0 aanbiedt, bekijk dan het
[alternatief: de CLI zelf vanuit de broncode bouwen](../13-mcp-inspector/README.md#installation).

### VS Code gebruiken

De Inspector start een eigen serverproces. Een afzonderlijke foutopsporingsstart in VS Code
start een ander proces, waardoor de onderbrekingspunten het serverproces van de Inspector niet
waarnemen. Gebruik stderr-logboeken of koppel een debugger aan het proces dat door de
client is gestart.

### Veelgebruikte tips voor foutopsporing

- Gebruik `stderr` voor logboekregistratie - schrijf nooit naar `stdout` omdat dit is gereserveerd voor MCP-berichten
- Zorg ervoor dat alle JSON-RPC-berichten door nieuwe regels zijn gescheiden
- Test eerst met eenvoudige tools voordat je complexe functionaliteit toevoegt
- Gebruik de Inspector om berichtindelingen te controleren

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Verbind je stdio-server met Claude Desktop

Nadat je je MCP-stdio-server hebt gebouwd, kun je deze verbinden met Claude Desktop
als afzonderlijke host, mits de MCP-client de protocolversie van de server ondersteunt.
Volg voor VS Code met Copilot de
[VS Code-les](../04-vscode/README.md) in plaats daarvan.

### Configuratie

1. **Voeg een MCP-serververmelding toe** aan `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) of `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Maak het bestand als het niet bestaat en behoud bestaande vermeldingen.
   Vervang het voorbeeldpad door het absolute pad naar je server:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Stel `command` in op het Python-uitvoerbare bestand in de omgeving waarin je
   de afhankelijkheden van de server hebt geïnstalleerd. Escape backslashes in Windows-paden
   als `\\` in JSON.

2. **Herstart Claude**: Sluit Claude af en open het opnieuw om de nieuwe serverconfiguratie te laden.

3. **Test de verbinding**: Begin een gesprek met Claude en probeer de tools van je server te gebruiken:
   - "Kun je me begroeten met de begroetingstool?"
   - "Bereken de som van 15 en 27"
   - "Wat zijn de servergegevens?"

### Voorbeeld van een TypeScript-stdio-server

De ingecheckte [TypeScript-oplossing](solution/typescript/README.md) implementeert deze vier tools. Het volledige toegangspunt is:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Voorbeeld van een .NET-stdio-server

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Samenvatting

In deze bijgewerkte les heb je geleerd hoe je:

- Lokale MCP-servers bouwt met het huidige **stdio-transport**
- Het verouderde HTTP+SSE-transport onderscheidt van stdio en Streamable HTTP
- Tools maakt die door MCP-clients kunnen worden aangeroepen
- Je server debugt met de MCP Inspector
- Je stdio-server integreert met VS Code en Claude

Stdio voorkomt dat een lokale onderliggend proces een HTTP-listener opent. Het
vervangt geen autorisatie, veilig toolontwerp of het moderne HTTP-transport voor
externe implementaties.


## Oefening: je stdio-server testen

Nu je je stdio-server hebt gebouwd, gaan we testen of deze correct werkt.

### Vereisten

1. Zorg dat Node.js en npm beschikbaar zijn voor Inspector 2.18.0.
2. Sla je servercode op als `server.py`.

### Testen met de Inspector

1. **Start de Inspector met je server**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Open de webinterface**, selecteer de moderne protocolmodus en maak verbinding.

3. **Test de tools**: 
   - Probeer de `get_greeting` tool uit met verschillende namen
   - Test de `calculate_sum` tool met verschillende getallen
   - Roep de `get_server_info` tool aan om servermetadata te bekijken

4. **Houd de communicatie in de gaten**: De Inspector toont de JSON-RPC-berichten die tussen client en server worden uitgewisseld.

### Wat je zou moeten zien

Wanneer je server correct start, zou je het volgende moeten zien:
- Servermogelijkheden vermeld in de Inspector
- Tools die beschikbaar zijn om te testen
- Geslaagde JSON-RPC-berichtuitwisselingen
- Toolreacties weergegeven in de interface

### Veelvoorkomende problemen en oplossingen

**De server start niet:**
- Controleer of alle afhankelijkheden zijn geïnstalleerd: `pip install "mcp[cli]>=2.3.0,<3"`
- Controleer de Python-syntaxis en inspringing
- Zoek naar foutmeldingen in de console

**Tools worden niet weergegeven:**
- Controleer of de `@server.tool()` decorators aanwezig zijn
- Controleer of de toolfuncties zijn gedefinieerd vóór `main()`
- Controleer of de server correct is geconfigureerd

**Verbindingsproblemen:**
- Controleer of de server het stdio-transport correct gebruikt
- Controleer of er geen andere processen tussenbeide komen
- Controleer de syntaxis van de Inspector-opdracht

## Opdracht

Voeg een lokale tool toe aan je server en test deze met verschillende invoerwaarden. Als je
ervoor kiest een externe API aan te roepen, verstuur dan geen gevoelige gegevens en behandel het
antwoord als niet-vertrouwd.
## Oplossing

[Oplossing](./solution/README.md) Hier is een mogelijke oplossing met werkende code.

## Belangrijkste punten

De belangrijkste punten uit dit hoofdstuk zijn:

- Het stdio-transport is de aanbevolen methode voor lokale MCP-servers.
- Met het stdio-transport kunnen MCP-servers en -clients naadloos communiceren via standaardinvoer- en -uitvoerstromen.
- Je kunt zowel de Inspector als Visual Studio Code gebruiken om stdio-servers rechtstreeks te gebruiken, waardoor debuggen en integreren eenvoudig is.

## Controleer je begrip

Waar moet een stdio-server diagnostische logboeken schrijven? Gebruik stderr; stdout bevat
MCP-berichten voor de client.

## Voorbeelden 

- [Java-calculator](../samples/java/calculator/README.md)
- [.NET-calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-calculator](../samples/javascript/README.md)
- [TypeScript-calculator](../samples/typescript/README.md)
- [Python-calculator](../../../../03-GettingStarted/samples/python) 

## Wat nu

Nu je hebt geleerd hoe je MCP-servers bouwt met het stdio-transport, kun je meer geavanceerde onderwerpen verkennen:

- **Volgende**: [HTTP-streaming met MCP (Streamable HTTP)](../06-http-streaming/README.md) - Lees meer over het andere ondersteunde transportmechanisme voor externe servers
- **Geavanceerd**: [Aanbevolen beveiligingsprocedures voor MCP](../../02-Security/README.md) - Implementeer beveiliging in je MCP-servers
- **Productie**: [Implementatiestrategieën](../09-deployment/README.md) - Implementeer je servers voor productiegebruik

## Aanvullende bronnen

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Huidige specificatie
- [MCP SDK-documentatie](https://github.com/modelcontextprotocol) - SDK-referenties voor alle talen
- [Voorbeelden uit de community](../../06-CommunityContributions/README.md) - Meer servervoorbeelden van de community

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->