# MCP-server med stdio-transport

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare. **Uppskattad tidsåtgång:** 45–90 minuter, exklusive förberedelser.
**Förkunskaper:** [Din första server](../01-first-server/README.md).

**Resa:** [Föregående: VS Code](../04-vscode/README.md) |
[Nästa: Streamable HTTP](../06-http-streaming/README.md).

Använd **stdio** när en klient startar en lokal serverprocess. Använd
**Streamable HTTP** för en separat värdbaserad server med autentisering
och HTTP-säkerhetskontroller. Ingen av transporterna är alltid säkrare
eller snabbare; välj utifrån din driftsättningsgräns.

stdio-transporten överför MCP-meddelanden via den underordnade processens standard
in- och utdata. Den äldre HTTP+SSE-transporten är föråldrad; det innebär inte att
SSE-svar i den aktuella Streamable HTTP-transporten är föråldrade.

## Översikt

Den här lektionen går igenom hur du skapar och använder MCP-servrar med stdio-transporten.

## Lärandemål

När lektionen är slut kan du:

- Skapa en MCP-server med stdio-transporten.
- Felsöka en MCP-server med Inspector.
- Använda en MCP-server med Visual Studio Code.
- Välja stdio för en lokalt hanterad klientprocess och HTTP för en värdbaserad server.


## stdio-transporten – så fungerar den

stdio-transporten är en av de två standardtransporterna i MCP-specifikationen
`2026-07-28`. Så här fungerar den:

- **Enkel kommunikation**: Servern läser JSON-RPC-meddelanden från standardindata (`stdin`) och skickar meddelanden till standardutdata (`stdout`).
- **Processbaserad**: Klienten startar MCP-servern som en underprocess.
- **Meddelandeformat**: Meddelanden är enskilda JSON-RPC-begäranden, aviseringar eller svar, avgränsade med radbrytningar.
- **Loggning**: Servern FÅR skriva UTF-8-strängar till standardfelutdata (`stderr`) för loggningsändamål.

### Viktiga krav:
- Meddelanden MÅSTE avgränsas med radbrytningar och FÅR INTE innehålla inbäddade radbrytningar
- Servern FÅR INTE skriva något till `stdout` som inte är ett giltigt MCP-meddelande
- Klienten FÅR INTE skriva något till serverns `stdin` som inte är ett giltigt MCP-meddelande

### TypeScript

Det [TypeScript-exemplet](#typescript-stdio-server-example) använder den moderna
serverstarten i stället för en äldre anslutning med handskakning.

### Python

Det [Python-labbet](#step-1-create-a-basic-stdio-server) skapar en `MCPServer`
(som heter `FastMCP` i SDK 1.x), registrerar verktyg med dekoratorer och startar
stdio-transporten med `server.run(transport="stdio")`.

### .NET

Det här fragmentet konfigurerar transporten; det fullständiga exemplet nedan
definierar även klassen `Tools` .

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

Till skillnad från servrar som använder den äldre HTTP+SSE-transporten:

- Kräver stdio-servrar ingen webbserverkonfiguration eller några HTTP-slutpunkter
- Startas som underprocesser av klienten
- Kommunicerar via strömmarna stdin/och stdout
- Är enklare att implementera och felsöka

## Övning: Skapa en stdio-server

När vi skapar servern behöver vi ha två saker i åtanke:

- Klienten startar servern som en underprocess och kommunicerar med den via stdin/och stdout, så ingen webbserver eller några HTTP-slutpunkter behövs.
- stdout är reserverat för JSON-RPC-meddelanden, så all loggning måste ske via stderr.

## Lab: Skapa en enkel MCP stdio-server

I det här labbet skapar du en lokal stdio-server med verktyg som en MCP-klient kan anropa.

### Förkunskaper

- Python 3.10 eller senare
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Grundläggande förståelse för asynkron programmering

## Viktiga skillnader jämfört med den föråldrade SSE-metoden

Här syftar den föråldrade metoden på den äldre HTTP+SSE-transporten, inte på
SSE-svarsformatet som används av Streamable HTTP.

**stdio-transport (Aktuell standard):**

- Enkel underprocessmodell – klienten startar servern som en underordnad process
- Kommunikation via stdin/och stdout med JSON-RPC-meddelanden
- Ingen HTTP-serverkonfiguration krävs
- Ingen nätverkslyssnare för den lokala serverprocessen
- Enklare felsökning och utveckling

**HTTP+SSE-transport** (föråldrad sedan
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Krävde en HTTP-server med SSE-slutpunkter
- Mer komplicerad konfiguration med webbserverinfrastruktur
- Ytterligare säkerhetsaspekter för HTTP-slutpunkter
- Ersatt av Streamable HTTP för webbaserade scenarier

### Skapa en server med stdio-transport

För att skapa vår stdio-server behöver vi:

1. **Importera de bibliotek som krävs** – Vi behöver MCP-serverkomponenterna och stdio-transporten
2. **Skapa en serverinstans** – Definiera servern med dess funktioner
3. **Definiera verktyg** – Lägg till den funktionalitet vi vill göra tillgänglig
4. **Konfigurera transporten** – Ställ in stdio-kommunikation
5. **Köra servern** – Starta servern och hantera meddelanden

Nu bygger vi den steg för steg:

### Steg 1: Skapa en grundläggande stdio-server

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

### Steg 2: Lägg till fler verktyg

Lägg till de här funktionerna i `server.py` före `if __name__ == "__main__"`
blocket. Annars startar servern innan de har registrerats.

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

### Steg 3: Kör servern

Spara koden som `server.py` och kör den från kommandoraden:

```bash
python server.py
```

Servern startar och väntar på indata från stdin. Den kommunicerar med JSON-RPC-meddelanden via stdio-transporten.

### Steg 4: Testa med Inspector

Du kan testa servern med MCP Inspector:

1. Starta Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Välj den **moderna** protokollseran och anslut till servern
3. Testa verktygen du har skapat

## Felsöka stdio-servern

### Använd MCP Inspector

MCP Inspector är ett användbart verktyg för att felsöka och testa MCP-servrar. Så här använder du det med din stdio-server:

1. **Kör Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Välj det moderna protokollläget och anslut**, och testa sedan servern:
   - Visa serverns funktioner
   - Testa verktyg med olika parametrar
   - Övervaka JSON-RPC-meddelanden
   - Felsök anslutningsproblem

Om ditt npm-register inte tillhandahåller Inspector 2.18.0 kan du läsa om
[alternativet att bygga från CLI-källkod](../13-mcp-inspector/README.md#installation).

### Använda VS Code

Inspector startar en egen serverprocess. En separat felsökningsstart i VS Code
startar en annan process, så brytpunkterna fångar inte upp Inspectors
server. Använd loggar via stderr eller anslut en felsökare till processen som
klienten startar.

### Vanliga felsökningstips

- Använd `stderr` för loggning – skriv aldrig till `stdout` eftersom den är reserverad för MCP-meddelanden
- Se till att alla JSON-RPC-meddelanden avgränsas med radbrytningar
- Börja med att testa enkla verktyg innan du lägger till komplicerad funktionalitet
- Använd Inspector för att verifiera meddelandeformaten

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Anslut stdio-servern till Claude Desktop

När du har skapat din MCP stdio-server kan du ansluta den till Claude Desktop
som en separat värd, om dess MCP-klient stöder serverns protokollversion.
Följ lektionen om
[VS Code](../04-vscode/README.md) i stället om du använder Copilot i VS Code.

### Konfiguration

1. **Lägg till en MCP-serverpost** i `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) eller `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Skapa filen om den inte finns och bevara befintliga poster.
   Ersätt exempelsökvägen med den absoluta sökvägen till servern:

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

   Ange `command` som sökvägen till Python-körfilen i den miljö där du
   installerade serverns beroenden. I Windows-sökvägar ska omvända snedstreck
   skrivas som `\\` i JSON.

2. **Starta om Claude**: Stäng och öppna Claude igen för att läsa in den nya serverkonfigurationen.

3. **Testa anslutningen**: Starta en konversation med Claude och prova att använda serverns verktyg:
   - ”Kan du hälsa på mig med hälsningsverktyget?”
   - ”Beräkna summan av 15 och 27”
   - ”Vad är serverinformationen?”

### Exempel på TypeScript stdio-server

Den versionshanterade [TypeScript-lösningen](solution/typescript/README.md) implementerar de här fyra verktygen. Här är den fullständiga startpunkten:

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

### Exempel på .NET stdio-server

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

## Sammanfattning

I den här uppdaterade lektionen har du lärt dig att:

- Skapa lokala MCP-servrar med den aktuella **stdio-transporten**
- Skilja den föråldrade HTTP+SSE-transporten från stdio och Streamable HTTP
- Skapa verktyg som MCP-klienter kan anropa
- Felsöka servern med MCP Inspector
- Integrera stdio-servern med VS Code och Claude

stdio gör att en lokal underordnad process slipper öppna en HTTP-lyssnare. Den
ersätter inte auktorisering, säker verktygsdesign eller den moderna HTTP-transporten för
fjärrdriftsättningar.


## Övning: Testa stdio-servern

Nu när du har byggt stdio-servern testar vi att den fungerar som den ska.

### Förkunskaper

1. Ha Node.js och npm tillgängliga för Inspector 2.18.0.
2. Spara serverkoden som `server.py`.

### Testa med Inspector

1. **Starta Inspector med servern**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Öppna webbgränssnittet**, välj det moderna protokollläget och anslut.

3. **Testa verktygen**: 
   - Prova verktyget `get_greeting` med olika namn
   - Testa verktyget `calculate_sum` med olika tal
   - Anropa verktyget `get_server_info` för att se serverns metadata

4. **Övervaka kommunikationen**: Inspector visar JSON-RPC-meddelandena som utbyts mellan klienten och servern.

### Det här bör du se

När servern startar som den ska bör du se:
- Serverfunktioner listade i Inspector
- Verktyg som kan testas
- JSON-RPC-meddelanden som utbyts utan problem
- Verktygssvar som visas i gränssnittet

### Vanliga problem och lösningar

**Servern startar inte:**
- Kontrollera att alla beroenden är installerade: `pip install "mcp[cli]>=2.3.0,<3"`
- Kontrollera Pythons syntax och indrag
- Leta efter felmeddelanden i konsolen

**Verktygen visas inte:**
- Kontrollera att `@server.tool()` dekoratorerna finns med
- Kontrollera att verktygsfunktionerna definieras före `main()`
- Kontrollera att servern är korrekt konfigurerad

**Anslutningsproblem:**
- Kontrollera att servern använder stdio-transporten på rätt sätt
- Kontrollera att inga andra processer stör
- Kontrollera syntaxen för Inspector-kommandot

## Uppgift

Lägg till ett lokalt verktyg på servern och testa det med flera indata. Om du
väljer att anropa ett externt API ska du undvika att skicka känsliga data och behandla dess
svar som opålitligt.
## Lösning

[Lösning](./solution/README.md) Här är en möjlig lösning med fungerande kod.

## Viktigaste punkterna

Det här är kapitlets viktigaste punkter:

- stdio-transporten är det rekommenderade alternativet för lokala MCP-servrar.
- stdio-transporten möjliggör smidig kommunikation mellan MCP-servrar och klienter med hjälp av standardströmmar för in- och utdata.
- Du kan använda både Inspector och Visual Studio Code för att direkt använda stdio-servrar, vilket gör felsökning och integrering enkel.

## Kontrollera dina kunskaper

Var ska en stdio-server skriva diagnostikloggar? Använd stderr; stdout skickar
MCP-meddelanden till klienten.

## Exempel 

- [Java-kalkylator](../samples/java/calculator/README.md)
- [.NET-kalkylator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkylator](../samples/javascript/README.md)
- [TypeScript-kalkylator](../samples/typescript/README.md)
- [Python-kalkylator](../../../../03-GettingStarted/samples/python) 

## Nästa steg

Nu när du har lärt dig att skapa MCP-servrar med stdio-transporten kan du utforska mer avancerade ämnen:

- **Nästa**: [HTTP-strömning med MCP (Streamable HTTP)](../06-http-streaming/README.md) – Läs om den andra transportmekanismen som stöds för fjärrservrar
- **Avancerat**: [Bästa praxis för MCP-säkerhet](../../02-Security/README.md) – Implementera säkerhet i MCP-servrarna
- **Produktion**: [Driftsättningsstrategier](../09-deployment/README.md) – Driftsätt servrarna för produktionsbruk

## Ytterligare resurser

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuell specifikation
- [Dokumentation för MCP SDK](https://github.com/modelcontextprotocol) – SDK-referenser för alla språk
- [Exempel från communityn](../../06-CommunityContributions/README.md) – Fler serverexempel från communityn

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->