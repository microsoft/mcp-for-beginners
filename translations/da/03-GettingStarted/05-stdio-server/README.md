# MCP-server med stdio-transport

Denne lektion omhandler [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder. **Anslået tidsforbrug:** 45–90 minutter, eksklusive opsætning.
**Forudsætning:** [Din første server](../01-first-server/README.md).

**Forløb:** [Forrige: VS Code](../04-vscode/README.md) |
[Næste: Streamable HTTP](../06-http-streaming/README.md).

Brug **stdio** når en klient starter en lokal serverproces. Brug
**Streamable HTTP** til en server, der hostes separat, med godkendelse
og HTTP-sikkerhedskontroller. Ingen af transportformerne er generelt mere sikker
eller hurtigere; vælg ud fra grænsen for din udrulning.

stdio-transporten overfører MCP-meddelelser via underprocessens standardinput
og standardoutput. Den ældre HTTP+SSE-transport er forældet; det betyder ikke, at
SSE-svar i den aktuelle Streamable HTTP er forældede.

## Oversigt

Denne lektion gennemgår, hvordan man bygger og bruger MCP-servere med stdio-transporten.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Bygge en MCP-server med stdio-transporten.
- Fejlfinde en MCP-server med Inspector.
- Bruge en MCP-server med Visual Studio Code.
- Vælge stdio til en lokalt styret proces og HTTP til en hostet server.


## stdio-transport – sådan fungerer den

stdio-transporten er en af de to standardtransportformer i MCP-specifikationen
`2026-07-28`. Sådan fungerer den:

- **Enkel kommunikation**: Serveren læser JSON-RPC-meddelelser fra standardinput (`stdin`) og sender meddelelser til standardoutput (`stdout`).
- **Procesbaseret**: Klienten starter MCP-serveren som en underproces.
- **Meddelelsesformat**: Meddelelser er individuelle JSON-RPC-anmodninger, notifikationer eller svar, adskilt af linjeskift.
- **Logføring**: Serveren MÅ skrive UTF-8-strenge til standardfejlstrømmen (`stderr`) med henblik på logføring.

### Vigtige krav:
- Meddelelser SKAL adskilles af linjeskift og MÅ IKKE indeholde indlejrede linjeskift
- Serveren MÅ IKKE skrive noget til `stdout` som ikke er en gyldig MCP-meddelelse
- Klienten MÅ IKKE skrive noget til serverens `stdin` som ikke er en gyldig MCP-meddelelse

### TypeScript

Det [TypeScript-eksempel](#typescript-stdio-server-example) bruger den moderne
serverindgang i stedet for en ældre håndtryksforbindelse.

### Python

Det [Python-laboratorium](#step-1-create-a-basic-stdio-server) opretter en `MCPServer`
(kaldet `FastMCP` i SDK 1.x), registrerer værktøjer med dekoratorer og starter
stdio-transporten med `server.run(transport="stdio")`.

### .NET

Dette fragment konfigurerer transporten; det fuldstændige eksempel nedenfor
definerer også klassen `Tools` .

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

I modsætning til servere, der bruger den ældre HTTP+SSE-transport, gælder følgende for stdio-servere:

- Kræver ikke opsætning af en webserver eller HTTP-endpoints
- Startes som underprocesser af klienten
- Kommunikerer via stdin/og stdout-strømme
- Er enklere at implementere og fejlfinde

## Øvelse: Opret en stdio-server

Når vi opretter serveren, skal vi huske på to ting:

- Klienten starter serveren som en underproces og kommunikerer med den via stdin/og stdout, så der er ikke brug for en webserver eller HTTP-endpoints.
- stdout er reserveret til JSON-RPC-meddelelser, så al logføring skal gå til stderr.

## Laboratorium: Opret en enkel MCP stdio-server

I dette laboratorium opretter du en lokal stdio-server med værktøjer, som en MCP-klient kan kalde.

### Forudsætninger

- Python 3.10 eller nyere
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Grundlæggende forståelse af asynkron programmering

## Vigtige forskelle fra den forældede SSE-tilgang

Her betyder den forældede tilgang den ældre HTTP+SSE-transport, ikke det
SSE-svarformat, der bruges af Streamable HTTP.

**stdio-transport (Aktuel standard):**

- Enkel underprocesmodel – klienten starter serveren som en underproces
- Kommunikation via stdin/og stdout med JSON-RPC-meddelelser
- Kræver ikke opsætning af en HTTP-server
- Ingen netværkslytter for den lokale serverproces
- Nemmere fejlfinding og udvikling

**HTTP+SSE-transport** (forældet siden
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Krævede en HTTP-server med SSE-endpoints
- Mere kompleks opsætning med webserverinfrastruktur
- Yderligere sikkerhedshensyn for HTTP-endpoints
- Er nu erstattet af Streamable HTTP til webbaserede scenarier

### Opret en server med stdio-transport

For at oprette vores stdio-server skal vi:

1. **Importere de nødvendige biblioteker** – Vi skal bruge MCP-serverkomponenterne og stdio-transporten
2. **Oprette en serverinstans** – Definere serveren med dens funktioner
3. **Definere værktøjer** – Tilføje den funktionalitet, vi vil stille til rådighed
4. **Konfigurere transporten** – Konfigurere stdio-kommunikation
5. **Køre serveren** – Starte serveren og håndtere meddelelser

Lad os gennemgå det trin for trin:

### Trin 1: Opret en grundlæggende stdio-server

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

### Trin 2: Tilføj flere værktøjer

Tilføj disse funktioner til `server.py` før `if __name__ == "__main__"`
blokken. Ellers starter serveren, før de er registreret.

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

### Trin 3: Kør serveren

Gem koden som `server.py` og kør den fra kommandolinjen:

```bash
python server.py
```

Serveren starter og venter på input fra stdin. Den kommunikerer med JSON-RPC-meddelelser via stdio-transporten.

### Trin 4: Test med Inspector

Du kan teste serveren med MCP Inspector:

1. Start Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Vælg den **moderne** protokolperiode, og opret forbindelse til serveren
3. Test de værktøjer, du har oprettet

## Fejlfinding af din stdio-server

### Brug MCP Inspector

MCP Inspector er et nyttigt værktøj til fejlfinding og test af MCP-servere. Sådan bruger du det sammen med din stdio-server:

1. **Kør Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Vælg moderne protokoltilstand, og opret forbindelse**, og test derefter serveren:
   - Se serverens funktioner
   - Test værktøjer med forskellige parametre
   - Overvåg JSON-RPC-meddelelser
   - Fejlfind forbindelsesproblemer

Hvis dit npm-register ikke tilbyder Inspector 2.18.0, kan du se
[alternativet med kildekodebygning via CLI](../13-mcp-inspector/README.md#installation).

### Brug af VS Code

Inspector starter sin egen serverproces. En separat VS Code-fejlfindingsstart
starter en anden proces, så dens breakpoints kan ikke observere Inspectors
server. Brug stderr-logfiler, eller tilknyt en debugger til processen, der startes af
klienten.

### Almindelige tip til fejlfinding

- Brug `stderr` til logføring – skriv aldrig til `stdout` da den er reserveret til MCP-meddelelser
- Sørg for, at alle JSON-RPC-meddelelser er adskilt af linjeskift
- Test først med enkle værktøjer, før du tilføjer kompleks funktionalitet
- Brug Inspector til at kontrollere meddelelsesformater

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Tilslut din stdio-server til Claude Desktop

Når du har bygget din MCP stdio-server, kan du tilslutte den til Claude Desktop
som en separat vært, hvis dens MCP-klient understøtter serverens protokolversion.
Følg vejledningen i
[VS Code-lektionen](../04-vscode/README.md) i stedet, hvis du bruger VS Code med Copilot.

### Konfiguration

1. **Tilføj en MCP-serverpost** i `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) eller `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Opret filen, hvis den ikke findes, og bevar eventuelle eksisterende poster.
   Erstat eksempelstien med den absolutte sti til din server:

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

   Angiv `command` som Python-fortolkeren i det miljø, hvor du
   installerede serverens afhængigheder. Escap backslashes i Windows-stier
   som `\\` i JSON.

2. **Genstart Claude**: Luk og genåbn Claude for at indlæse den nye serverkonfiguration.

3. **Test forbindelsen**: Start en samtale med Claude, og prøv at bruge serverens værktøjer:
   - "Kan du hilse på mig med hilsenværktøjet?"
   - "Beregn summen af 15 og 27"
   - "Hvad er serveroplysningerne?"

### Eksempel på en TypeScript stdio-server

Den indcheckede [TypeScript-løsning](solution/typescript/README.md) implementerer disse fire værktøjer. Her er dens fuldstændige indgangspunkt:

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

### Eksempel på en .NET stdio-server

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

## Opsummering

I denne opdaterede lektion har du lært at:

- Bygge lokale MCP-servere med den aktuelle **stdio-transport**
- Skelne den forældede HTTP+SSE-transport fra stdio og Streamable HTTP
- Oprette værktøjer, som MCP-klienter kan kalde
- Fejlfinde serveren med MCP Inspector
- Integrere din stdio-server med VS Code og Claude

stdio undgår at åbne en HTTP-lytter for en lokal underproces. Den
erstatter ikke godkendelse, sikkert værktøjsdesign eller den moderne HTTP-transport til
fjernimplementeringer.


## Øvelse: Test din stdio-server

Nu, hvor du har bygget din stdio-server, skal vi teste, at den fungerer korrekt.

### Forudsætninger

1. Sørg for, at Node.js og npm er tilgængelige til Inspector 2.18.0.
2. Gem serverkoden som `server.py`.

### Test med Inspector

1. **Start Inspector med din server**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Åbn webgrænsefladen**, vælg moderne protokoltilstand, og opret forbindelse.

3. **Test værktøjerne**: 
   - Prøv værktøjet `get_greeting` med forskellige navne
   - Test værktøjet `calculate_sum` med forskellige tal
   - Kald værktøjet `get_server_info` for at se serverens metadata

4. **Overvåg kommunikationen**: Inspector viser de JSON-RPC-meddelelser, der udveksles mellem klienten og serveren.

### Det, du bør se

Når serveren starter korrekt, bør du se:
- Serverfunktioner, der vises i Inspector
- Værktøjer, der er tilgængelige til test
- Vellykkede JSON-RPC-meddelelsesudvekslinger
- Værktøjssvar, der vises i grænsefladen

### Almindelige problemer og løsninger

**Serveren starter ikke:**
- Kontrollér, at alle afhængigheder er installeret: `pip install "mcp[cli]>=2.3.0,<3"`
- Kontrollér Python-syntaks og indrykning
- Se efter fejlmeddelelser i konsollen

**Værktøjer vises ikke:**
- Sørg for, at `@server.tool()` dekoratorerne er til stede
- Kontrollér, at værktøjsfunktionerne er defineret før `main()`
- Kontrollér, at serveren er konfigureret korrekt

**Forbindelsesproblemer:**
- Sørg for, at serveren bruger stdio-transporten korrekt
- Kontrollér, at ingen andre processer forstyrrer
- Kontrollér syntaksen for Inspector-kommandoen

## Opgave

Føj et lokalt værktøj til din server, og test det med flere input. Hvis du
vælger at kalde et eksternt API, skal du undgå at sende følsomme data og behandle dets
svar som ikke-betroet.
## Løsning

[Løsning](./solution/README.md) Her er en mulig løsning med fungerende kode.

## Vigtigste pointer

De vigtigste pointer fra dette kapitel er følgende:

- stdio-transporten er den anbefalede metode til lokale MCP-servere.
- stdio-transporten muliggør problemfri kommunikation mellem MCP-servere og klienter via standardinput- og standardoutputstrømme.
- Du kan bruge både Inspector og Visual Studio Code til at anvende stdio-servere direkte, hvilket gør fejlfinding og integration ligetil.

## Test din forståelse

Hvor skal en stdio-server skrive diagnosticeringslogfiler? Brug stderr; stdout indeholder
MCP-meddelelser til klienten.

## Eksempler 

- [Java-beregner](../samples/java/calculator/README.md)
- [.NET-beregner](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-beregner](../samples/javascript/README.md)
- [TypeScript-beregner](../samples/typescript/README.md)
- [Python-beregner](../../../../03-GettingStarted/samples/python) 

## Hvad er det næste?

Nu, hvor du har lært at bygge MCP-servere med stdio-transporten, kan du udforske mere avancerede emner:

- **Næste**: [HTTP-streaming med MCP (Streamable HTTP)](../06-http-streaming/README.md) – Lær om den anden understøttede transportmekanisme til fjernservere
- **Avanceret**: [Bedste praksis for MCP-sikkerhed](../../02-Security/README.md) – Implementer sikkerhed i dine MCP-servere
- **Produktion**: [Udrulningsstrategier](../09-deployment/README.md) – Udrul dine servere til produktionsbrug

## Yderligere ressourcer

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuel specifikation
- [Dokumentation til MCP SDK](https://github.com/modelcontextprotocol) – SDK-referencer for alle sprog
- [Eksempler fra fællesskabet](../../06-CommunityContributions/README.md) – Flere servereksempler fra fællesskabet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->