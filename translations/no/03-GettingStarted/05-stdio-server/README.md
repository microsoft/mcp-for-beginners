# MCP-server med stdio-transport

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner. **Estimert tidsbruk:** 45–90 minutter, uten oppsett.
**Forkunnskaper:** [Din første server](../01-first-server/README.md).

**Læringsløp:** [Forrige: VS Code](../04-vscode/README.md) |
[Neste: Streamable HTTP](../06-http-streaming/README.md).

Bruk **stdio** når en klient starter en lokal serverprosess. Bruk
**Streamable HTTP** for en server som driftes separat, med autentisering
og HTTP-sikkerhetskontroller. Ingen av transportene er alltid sikrere
eller raskere; velg ut fra grensene for distribusjonsmiljøet ditt.

stdio-transporten overfører MCP-meldinger via barneprosessens standard
inn- og utdata. Den eldre HTTP+SSE-transporten er avviklet; det betyr ikke at
SSE-svar innenfor gjeldende Streamable HTTP er avviklet.

## Oversikt

Denne leksjonen tar for seg hvordan du bygger og bruker MCP-servere med stdio-transporten.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Bygge en MCP-server med stdio-transporten.
- Feilsøke en MCP-server med Inspector.
- Bruke en MCP-server med Visual Studio Code.
- Velge stdio for en lokal prosess som administreres av klienten, og HTTP for en server som driftes separat.


## stdio-transporten – slik fungerer den

stdio-transporten er en av de to standardtransportene i MCP-spesifikasjonen
`2026-07-28`. Slik fungerer den:

- **Enkel kommunikasjon**: Serveren leser JSON-RPC-meldinger fra standard inndata (`stdin`) og sender meldinger til standard utdata (`stdout`).
- **Prosessbasert**: Klienten starter MCP-serveren som en underprosess.
- **Meldingsformat**: Meldingene er individuelle JSON-RPC-forespørsler, varsler eller svar, avgrenset av linjeskift.
- **Logging**: Serveren KAN skrive UTF-8-strenger til standard feilutdata (`stderr`) for logging.

### Viktige krav:
- Meldinger MÅ avgrenses med linjeskift og MÅ IKKE inneholde innebygde linjeskift
- Serveren MÅ IKKE skrive noe til `stdout` som ikke er en gyldig MCP-melding
- Klienten MÅ IKKE skrive noe til serverens `stdin` som ikke er en gyldig MCP-melding

### TypeScript

Det [TypeScript-eksempelet](#typescript-stdio-server-example) bruker den moderne
serveroppføringen i stedet for en eldre tilkobling med håndtrykk.

### Python

Det [Python-laboratoriet](#step-1-create-a-basic-stdio-server) oppretter en `MCPServer`
(som kalles `FastMCP` i SDK 1.x), registrerer verktøy med dekoratorer og starter
stdio-transporten med `server.run(transport="stdio")`.

### .NET

Dette fragmentet konfigurerer transporten; det fullstendige eksempelet nedenfor
definerer også `Tools` klassen.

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

I motsetning til servere som bruker den eldre HTTP+SSE-transporten, gjør stdio-servere følgende:

- Krever ikke oppsett av en webserver eller HTTP-endepunkter
- Startes som underprosesser av klienten
- Kommuniserer via stdin/og stdout-strømmer
- Er enklere å implementere og feilsøke

## Øvelse: Opprette en stdio-server

Når vi oppretter serveren, må vi ha to ting i bakhodet:

- Klienten starter serveren som en underprosess og kommuniserer med den via stdin/og stdout, så det trengs ingen webserver eller HTTP-endepunkter.
- stdout er forbeholdt JSON-RPC-meldinger, så all logging må gå til stderr.

## Laboratorium: Opprette en enkel MCP stdio-server

I dette laboratoriet oppretter du en lokal stdio-server med verktøy som en MCP-klient kan kalle.

### Forutsetninger

- Python 3.10 eller nyere
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Grunnleggende forståelse av asynkron programmering

## Viktige forskjeller fra den avviklede SSE-tilnærmingen

Her viser den avviklede tilnærmingen til den eldre HTTP+SSE-transporten, ikke til
SSE-svarformatet som brukes av Streamable HTTP.

**stdio-transport (Gjeldende standard):**

- Enkel underprosessmodell – klienten starter serveren som en barneprosess
- Kommunikasjon via stdin/og stdout med JSON-RPC-meldinger
- Krever ikke oppsett av HTTP-server
- Ingen nettverkslytter for den lokale serverprosessen
- Enklere feilsøking og utvikling

**HTTP+SSE-transport** (avviklet siden
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Krevde en HTTP-server med SSE-endepunkter
- Mer komplisert oppsett med webserverinfrastruktur
- Flere sikkerhetshensyn knyttet til HTTP-endepunkter
- Nå erstattet av Streamable HTTP for nettbaserte scenarioer

### Opprette en server med stdio-transport

For å opprette stdio-serveren må vi:

1. **Importere de nødvendige bibliotekene** – Vi trenger MCP-serverkomponentene og stdio-transporten
2. **Opprette en serverinstans** – Definere serveren med funksjonene den støtter
3. **Definere verktøy** – Legge til funksjonaliteten vi vil gjøre tilgjengelig
4. **Konfigurere transporten** – Konfigurere stdio-kommunikasjon
5. **Kjøre serveren** – Starte serveren og håndtere meldinger

La oss bygge dette trinn for trinn:

### Trinn 1: Opprette en grunnleggende stdio-server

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

### Trinn 2: Legge til flere verktøy

Legg til disse funksjonene i `server.py` før `if __name__ == "__main__"`
blokken. Ellers starter serveren før de er registrert.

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

### Trinn 3: Kjøre serveren

Lagre koden som `server.py` og kjør den fra kommandolinjen:

```bash
python server.py
```

Serveren starter og venter på inndata fra stdin. Den kommuniserer med JSON-RPC-meldinger over stdio-transporten.

### Trinn 4: Teste med Inspector

Du kan teste serveren med MCP Inspector:

1. Start Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Velg den **moderne** protokollæraen, og koble til serveren
3. Test verktøyene du har opprettet

## Feilsøking av stdio-serveren

### Bruke MCP Inspector

MCP Inspector er et nyttig verktøy for feilsøking og testing av MCP-servere. Slik bruker du det med stdio-serveren:

1. **Kjør Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Velg moderne protokollmodus og koble til**, og test deretter serveren:
   - Vis serverfunksjoner
   - Test verktøy med ulike parametere
   - Overvåk JSON-RPC-meldinger
   - Feilsøk tilkoblingsproblemer

Hvis npm-registeret ditt ikke tilbyr Inspector 2.18.0, kan du se
[alternativet for å bygge fra CLI-kildekoden](../13-mcp-inspector/README.md#installation).

### Bruke VS Code

Inspector starter sin egen serverprosess. En separat feilsøkingsstart i VS Code
starter en annen prosess, så bruddpunktene der vil ikke fange opp Inspectors
server. Bruk logger til stderr, eller koble en feilsøker til prosessen som
klienten starter.

### Vanlige tips for feilsøking

- Bruk `stderr` til logging – skriv aldri til `stdout` siden dette er forbeholdt MCP-meldinger
- Kontroller at alle JSON-RPC-meldinger er avgrenset med linjeskift
- Test først med enkle verktøy før du legger til kompleks funksjonalitet
- Bruk Inspector til å kontrollere meldingsformatene

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Koble stdio-serveren til Claude Desktop

Når du har bygget MCP stdio-serveren, kan du koble den til Claude Desktop
som en separat vert, hvis MCP-klienten støtter serverens protokollversjon.
Følg
[VS Code-leksjonen](../04-vscode/README.md) i stedet for å bruke VS Code med Copilot.

### Konfigurasjon

1. **Legg til en MCP-serveroppføring** i `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) eller `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Opprett filen hvis den ikke finnes, og behold eksisterende oppføringer.
   Bytt ut eksempelbanen med den absolutte banen til serveren:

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

   Angi `command` til Python-kjøringsfilen i miljøet der du
   installerte serverens avhengigheter. Escape omvendte skråstreker i Windows-baner
   som `\\` i JSON.

2. **Start Claude på nytt**: Lukk og åpne Claude på nytt for å laste inn den nye serverkonfigurasjonen.

3. **Test tilkoblingen**: Start en samtale med Claude, og prøv å bruke serverens verktøy:
   - «Kan du hilse på meg med hilseverktøyet?»
   - «Beregn summen av 15 og 27»
   - «Hva er serverinformasjonen?»

### Eksempel på TypeScript stdio-server

Den innsjekkede [TypeScript-løsningen](solution/typescript/README.md) implementerer disse fire verktøyene. Her er det fullstendige startpunktet:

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

### Eksempel på .NET stdio-server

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

## Oppsummering

I denne oppdaterte leksjonen har du lært hvordan du kan:

- Bygge lokale MCP-servere med den gjeldende **stdio-transporten**
- Skille den avviklede HTTP+SSE-transporten fra stdio og Streamable HTTP
- Opprette verktøy som MCP-klienter kan kalle
- Feilsøke serveren med MCP Inspector
- Integrere stdio-serveren med VS Code og Claude

Stdio unngår å åpne en HTTP-lytter for en lokal barneprosess. Det
erstatter ikke autorisasjon, sikker verktøyutforming eller den moderne HTTP-transporten for
fjerndistribusjoner.


## Øvelse: Teste stdio-serveren

Nå som du har bygget stdio-serveren, skal vi teste at den fungerer som den skal.

### Forutsetninger

1. Node.js og npm må være tilgjengelige for Inspector 2.18.0.
2. Lagre serverkoden som `server.py`.

### Teste med Inspector

1. **Start Inspector med serveren**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Åpne webgrensesnittet**, velg moderne protokollmodus, og koble til.

3. **Test verktøyene**: 
   - Prøv `get_greeting` verktøyet med ulike navn
   - Test `calculate_sum` verktøyet med forskjellige tall
   - Kall `get_server_info` verktøyet for å se servermetadata

4. **Overvåk kommunikasjonen**: Inspector viser JSON-RPC-meldingene som utveksles mellom klienten og serveren.

### Dette skal du se

Når serveren starter som den skal, skal du se:
- Serverfunksjoner oppført i Inspector
- Verktøy som er tilgjengelige for testing
- Vellykket utveksling av JSON-RPC-meldinger
- Verktøysvar vist i grensesnittet

### Vanlige problemer og løsninger

**Serveren starter ikke:**
- Kontroller at alle avhengigheter er installert: `pip install "mcp[cli]>=2.3.0,<3"`
- Kontroller Python-syntaks og innrykk
- Se etter feilmeldinger i konsollen

**Verktøyene vises ikke:**
- Kontroller at `@server.tool()` dekoratorene er på plass
- Kontroller at verktøyfunksjonene er definert før `main()`
- Kontroller at serveren er riktig konfigurert

**Tilkoblingsproblemer:**
- Kontroller at serveren bruker stdio-transporten riktig
- Kontroller at ingen andre prosesser forstyrrer
- Kontroller syntaksen for Inspector-kommandoen

## Oppgave

Legg til et lokalt verktøy på serveren, og test det med flere inndata. Hvis du
velger å kalle et eksternt API, må du unngå å sende sensitive data og behandle svaret
som ikke-pålitelig.
## Løsning

[Løsning](./solution/README.md) Her er en mulig løsning med fungerende kode.

## Viktig å huske

Dette er de viktigste punktene fra dette kapittelet:

- stdio-transporten er den anbefalte mekanismen for lokale MCP-servere.
- stdio-transporten gir sømløs kommunikasjon mellom MCP-servere og klienter via standard inn- og utstrømmer.
- Du kan bruke både Inspector og Visual Studio Code til å bruke stdio-servere direkte, noe som gjør feilsøking og integrasjon enkelt.

## Sjekk hva du har lært

Hvor bør en stdio-server skrive diagnostiske logger? Bruk stderr; stdout overfører
MCP-meldinger til klienten.

## Eksempler 

- [Java-kalkulator](../samples/java/calculator/README.md)
- [.NET-kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkulator](../samples/javascript/README.md)
- [TypeScript-kalkulator](../samples/typescript/README.md)
- [Python-kalkulator](../../../../03-GettingStarted/samples/python) 

## Hva nå?

Nå som du har lært hvordan du bygger MCP-servere med stdio-transporten, kan du utforske mer avanserte emner:

- **Neste**: [HTTP-strømming med MCP (Streamable HTTP)](../06-http-streaming/README.md) – Lær om den andre støttede transportmekanismen for eksterne servere
- **Avansert**: [Beste praksis for MCP-sikkerhet](../../02-Security/README.md) – Implementer sikkerhet i MCP-serverne dine
- **Produksjon**: [Strategier for distribusjon](../09-deployment/README.md) – Distribuer serverne dine for bruk i produksjon

## Flere ressurser

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Gjeldende spesifikasjon
- [Dokumentasjon for MCP SDK](https://github.com/modelcontextprotocol) – SDK-referanser for alle språk
- [Eksempler fra fellesskapet](../../06-CommunityContributions/README.md) – Flere servereksempler fra fellesskapet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->