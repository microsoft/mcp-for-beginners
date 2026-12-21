# Opprette en klient

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner. **Anslått tidsbruk:** 45–90 minutter, utenom oppsett.
**Forkunnskaper:** [Din første server](../01-first-server/README.md).

**Læringsløp:** [Forrige: Første server](../01-first-server/README.md) |
[Neste: Klient med en LLM](../03-llm-client/README.md).

Klienter er tilpassede applikasjoner eller skript som kommuniserer direkte med en MCP-server for å be om ressurser, verktøy og ledetekster. I motsetning til inspeksjonsverktøyet, som tilbyr et grafisk grensesnitt for samhandling med serveren, lar det å skrive din egen klient deg samhandle programmatisk og automatisert. Dette gjør det mulig for utviklere å integrere MCP-funksjoner i egne arbeidsflyter, automatisere oppgaver og lage tilpassede løsninger som dekker spesifikke behov.

## Oversikt

Denne leksjonen introduserer konseptet klienter i Model Context Protocol- (MCP) økosystemet. Du lærer hvordan du skriver din egen klient og kobler den til en MCP-server.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Forstå hva en klient kan gjøre.
- Skrive din egen klient.
- Koble klienten til en MCP-server og teste den for å sikre at serveren fungerer som forventet.

## Hva må til for å skrive en klient?

For å skrive en klient må du gjøre følgende:

- **Importer de riktige bibliotekene**. Du bruker det samme biblioteket som tidligere, men andre konstruksjoner.
- **Opprett en klientinstans**. Dette innebærer å opprette en klientinstans og koble den til den valgte transportmetoden.
- **Bestem hvilke ressurser som skal listes opp**. MCP-serveren din har ressurser, verktøy og ledetekster; du må bestemme hvilke av dem som skal listes opp.
- **Integrer klienten i et vertsprogram**. Når du kjenner serverens funksjoner, må du integrere den i vertsprogrammet, slik at den tilsvarende serverfunksjonen kalles når en bruker skriver en ledetekst eller en annen kommando.

Nå som vi har en overordnet forståelse av hva vi skal gjøre, skal vi se på et eksempel.

### Hvilken forespørsel kommer først?

I `2026-07-28` finnes det ingen `initialize` håndtrykk og ikke noe påkrevd første kall.
Hver forespørsel inneholder protokollversjonen og klientfunksjonene i `_meta`,
så begge disse kan være den første forespørselen:

| Første forespørsel | Når klienten velger den | Hva serveren returnerer |
| --- | --- | --- |
| `server/discover` | Den vil ha de støttede versjonene og serverfunksjonene før den gjør noe annet. | `supportedVersions`, funksjoner og serverinformasjon. |
| `tools/list` (eller en annen vanlig forespørsel) | Den vet allerede hvilken versjon den vil bruke. | Det vanlige resultatet, eller `-32022` med de støttede versjonene hvis versjonen er feil. |

Servere MÅ implementere `server/discover`; klienter KAN kalle den. Flere av
eksemplene nedenfor utfører oppdagelse først; det er et valg disse klientene tar, ikke en
protokollregel. Det `first-request-without-discovery` trinnet i
[3.17-wire-transkripsjonen](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) viser at den
andre rekkefølgen fungerer mot en ekte server.

Hvis du vil øve med lokal kode og prosessrettigheter, kan du prøve
[Python-øvelsen med stdio for kodeoppslag](./solution/python/code-lookup/README.md).
Den bruker et midlertidig repositorium og krever verken en modell eller en skykonto.

### Eksempel på en klient

La oss se på denne eksempelklienten:

### TypeScript

Denne komplette klienten kjøres fra `solution/typescript` etter `npm ci` og `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

Den innsjekkede klientens `for...in` løkke skriver ut ressursindekser, ikke ressursnavn. Den skriver ikke ut noen ressursindekser hvis serveren ikke lister opp konkrete
ressurser; maler listes opp separat.
Maler listes opp separat.

## Øvelse: Skrive en klient

Som nevnt ovenfor skal vi gå grundig gjennom koden, og du kan gjerne følge med og kode selv hvis du vil.
Velg ett språk. Følgende kodebiter bygger på hverandre. I Python
plasserer du kodebitene for oppføring og kall inne i den tilkoblede `async with`
blokken, før den avsluttes. De lenkede løsningene inneholder komplette filer.

### -1- Importer bibliotekene

Importer klient- og transportbibliotekene. Med **stdio**, starter en klient en
lokal server og utveksler meldinger gjennom standard inn- og utdata.
Se
[Streamable HTTP](../06-http-streaming/README.md)for en server som driftes separat. Den eldre HTTP+SSE-
transporten er avviklet; ikke bruk den i nye implementeringer.

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

I Java oppretter du en klient som kobler seg til MCP-serveren fra forrige øvelse. Bruk den samme Java Spring Boot-prosjektstrukturen som i [Komme i gang med MCP-serveren](../../../../03-GettingStarted/01-first-server/solution/java)og opprett en ny Java-klasse med navnet `SDKClient` i `src/main/java/com/microsoft/mcp/sample/client/` mappen, og legg til følgende importer:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Du må legge til følgende avhengigheter i `Cargo.toml` filen.

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

Deretter kan du importere de nødvendige bibliotekene i klientkoden.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

La oss gå videre til opprettelsen av klienten.

### -2- Opprette klient og transport

Vi må opprette en instans av transporten og en av klienten:

#### TypeScript

Angi revisjonen eksplisitt. `connect()` utfører `server/discover`; en server som ikke tilbyr denne versjonen, mislykkes i stedet for å gå stille tilbake til en eldre versjon.

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

I dette eksemplet `StdioServerParameters` identifiserer serverprosessen.
`main` kobler til klienten, sender en oppdagelsesforespørsel, validerer svaret
og tar i bruk serverens annonserte funksjoner. Inngangspunktet kjøres `main`
med `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

I koden ovenfor har vi:

- Importert de nødvendige bibliotekene.
- Opprettet en stdio-transport og en klient `mcpClient`. Sistnevnte bruker vi til å liste opp og kalle funksjoner på MCP-serveren.

Argumentet peker på en kompilert server-DLL. Bygg det tilhørende
[serverprosjektet](./solution/server/README.md) før du kjører denne klienten.

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

I koden ovenfor har vi:

- Opprettet en main-metode som setter opp en Streamable HTTP-transport som peker på `http://localhost:8080`; den kommuniserer med serverens standard MCP-endepunkt, `/mcp`.
- Opprettet en klientklasse som tar transporten som en konstruktørparameter.
- Opprettet en synkron klient fra den offisielle SDK-ens `io.modelcontextprotocol.modern` pakke og utført oppdagelse `2026-07-28`.
- Bruk `HttpClientMcpTransport` for Streamable HTTP per forespørsel, uten eldre initialisering eller protokolløkter.

#### Rust

Den innsjekkede Rust-klienten starter serveren fra `03-GettingStarted/01-first-server/solution/rust`. Den bruker oppdagelse med `2026-07-28` som eneste foretrukne versjon.

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- Liste opp serverens funksjoner

Nå har vi en klient som kan koble til når programmet kjøres. Den lister imidlertid ikke opp funksjonene, så la oss gjøre det nå:

#### TypeScript

Undersøk serverens annonserte funksjoner:

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

Her lister vi opp tilgjengelige ressurser, `list_resources()` og verktøy, `list_tools` og skriver dem ut.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Ovenfor ser vi et eksempel på hvordan vi kan liste opp verktøyene på serveren. Deretter skriver vi ut navnet på hvert verktøy.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

I koden ovenfor har vi:

- Kalt `client.tools().list()` for å hente serverens verktøy.
- Mottatt et `ListToolsResult` som inneholder informasjon om alle verktøyene, inkludert navn, beskrivelser og inndataskjemaer.

Protokollen definerer ikke lenger `ping`. Når du må kontrollere støtte for versjoner eller funksjoner, kaller du `server/discover`.

Flott, nå har vi hentet alle funksjonene. Spørsmålet er når vi skal bruke dem. Denne klienten er ganske enkel, i den forstand at vi må kalle funksjonene uttrykkelig når vi trenger dem. I neste kapittel lager vi en mer avansert klient som har tilgang til sin egen store språkmodell, en LLM. Foreløpig skal vi se hvordan vi kan kalle funksjonene på serveren:

#### Rust

I `main` funksjonen leser du serverinformasjonen og lister opp noen av funksjonene etter at du har koblet til klienten. Det finnes ikke noe `initialize` håndtrykk; hver forespørsel inneholder sine egne protokollmetadata.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Kalle funksjoner

For å kalle funksjonene må vi sørge for at vi angir de riktige argumentene, og i noen tilfeller navnet på funksjonen vi vil kalle.

#### TypeScript

Les hilsenen, hent gjennomgangsledeteksten og kall addisjon:

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Python

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

I koden ovenfor har vi:

- Kalt en ressurs med navnet `greeting` ved hjelp av `read_resource`.
- Kalt et verktøy med navnet `add` ved hjelp av `call_tool`.

#### .NET

1. La oss legge til kode for å kalle et verktøy:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Slik skriver du ut resultatet med kode som håndterer det:

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Java

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

I koden ovenfor har vi:

- Kalt kalkulatorverktøy ved hjelp av den moderne SDK-ens `client.tool(...).arguments(...).call()` bygger.
- Hvert verktøykall angir verktøynavnet og et `Map` med argumentene verktøyet krever.
- Serververktøyene forventer bestemte parameternavn, (som «a» og «b» for matematiske operasjoner).
- Resultatene returneres som `CallToolResult` objekter som inneholder svaret fra serveren.

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- Kjøre klienten

Skriv følgende kommando i terminalen for å kjøre klienten:

#### TypeScript

Kjør fra `solution/typescript`:

```sh
npm ci
npm run build
npm run client
```

Klienten starter det tilhørende `build/index.js` serverprosjektet; du trenger ikke et eget serverterminalvindu.

#### Python

Gå til `solution/python`og følg
[instruksjonene for oppsett](./solution/python/README.md), og kjør deretter:

```sh
python client.py
```

#### .NET

Bygg det tilhørende [serverprosjektet](./solution/server/README.md)og kjør deretter
klienten fra `solution/dotnet`:

```sh
dotnet run
```

#### Java

Kontroller først at MCP-serveren kjører på `http://localhost:8080`. Kjør deretter klienten:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Alternativt kan du kjøre hele klientprosjektet som finnes i løsningsmappen `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Gå til `solution/rust`og følg
[oppsettveiledningen for Rust](./solution/rust/README.md), og kjør deretter:

```bash
cargo fmt
cargo run
```

## Oppgave

I denne oppgaven bruker du det du har lært om å opprette en klient, men lager din egen klient.

Her er en server du kan bruke og kalle fra klientkoden. Se om du kan legge til flere funksjoner på serveren for å gjøre den mer interessant.

### TypeScript

Bruk denne eksisterende serveren i oppgaven. Legg til et verktøy, og utvid deretter den versjonslåste klienten slik at den kaller det:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

Se de offisielle eksemplene for hvordan du legger til [ledetekster](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) og [ressurser](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Se også denne lenken for hvordan du kaller [ledetekster og ressurser](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

I [forrige del](../../../../03-GettingStarted/01-first-server)lærte du hvordan du oppretter en enkel MCP-server med Rust. Du kan fortsette å bygge videre på den eller se denne lenken for flere eksempler på MCP-servere basert på Rust: [Eksempler på MCP-servere](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Løsning

I **løsningsmappen** finner du klienter for de ulike språkene. Noen starter en
lokal server, mens Java-klienten kobler seg til en server som kjører separat.
Funksjoner og oppsett varierer; følg README-filen for språket ditt.

### 📁 Løsningsstruktur

Velg et språk i [løsningsoversikten](./solution/README.md). Hver løsning
har egne prosjektfiler og en oppsettveiledning. Katalogen `solution/server` inneholder
en ekstra .NET-server.

### 🚀 Dette inneholder hver løsning

Hver språkløsning inneholder et prosjekt eller skript og en README-fil
med instruksjoner for oppsett og kjøring.

### 📖 Bruke løsningene

Følg README-filen for det valgte språket for å installere avhengigheter, bygge og kjøre
klienten. **Eksempel på TypeScript-utdata** inkluderer et ledetekstobjekt og en hilsen
malen, ressursteksten og et verktøyresultat. For eksempel:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Du finner fullstendig dokumentasjon og trinnvise instruksjoner her: **[📖 Løsningsdokumentasjon](./solution/README.md)**

## 🎯 Fullstendige eksempler

Disse frittstående eksemplene illustrerer ulike klientoperasjoner. De implementerer ikke
alle de samme funksjonene eller bruker samme transport.

### Tilgjengelige fullstendige eksempler

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java-klient som bruker Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Fullstendig C# -klient som bruker stdio-transport med automatisk oppstart av serveren |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript-klient som demonstrerer verktøy, en ressurs og en ledetekst |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynkron Python-klient som følger sidevekslingsmarkører for å liste opp alle tilgjengelige verktøy |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Gjeldende Rust-klient som bruker Tokio til asynkrone operasjoner |

**Hva som erstattet dette:** Den dupliserte Rust-oppføringen ble fjernet fordi den brukte
den eldre livssyklusen og en søsterbane til serveren som ikke finnes. Bruk den kjørbare
[Rust-løsningen](./solution/rust/README.md), som velger moderne oppdagelse.
Se [endringsloggen for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
for det fjernede håndtrykket.

### Kom i gang med fullstendige eksempler

1. **Velg språket du foretrekker** fra tabellen ovenfor
2. **Gå gjennom den fullstendige eksempelfilen** for å forstå hele implementeringen
3. **Kjør eksemplet** ved hjelp av [`complete_examples.md`](./complete_examples.md)
   eller Rust-veiledningen for løsningen
4. **Endre og utvid** eksemplet for ditt spesifikke bruksområde

Du finner detaljert dokumentasjon om hvordan du kjører og tilpasser disse eksemplene her: **[📖 Dokumentasjon for fullstendige eksempler](./complete_examples.md)**

### 💡 Løsning kontra fullstendige eksempler

| **Løsningsmappe** | **Fullstendige eksempler** |
|--------------------|--------------------- |
| Fullstendig prosjektstruktur med byggfiler | Implementeringer i én fil |
| Klar til å kjøre med avhengigheter | Fokuserte kodeeksempler |
| Språkspesifikt prosjekt | Pedagogisk referanse |
| Språkspesifikke verktøy | Sammenligning på tvers av språk |

Begge tilnærmingene er nyttige – bruk **løsningsmappen** for komplette prosjekter og **de fullstendige eksemplene** til læring og som referanse.

## Viktig å huske

De viktigste punktene i dette kapitlet om klienter er følgende:

- Kan brukes både til å oppdage og kalle opp funksjoner på serveren.
- Kan starte en server samtidig som klienten starter seg selv (som i dette kapitlet) men klienter kan også koble seg til servere som allerede kjører.
- Er en flott måte å teste serverfunksjoner på, i tillegg til alternativer som Inspector, slik det ble beskrevet i forrige kapittel.

## Sjekk forståelsen din

Hvorfor liste opp verktøy før man kaller et av dem? Listen forteller klienten hvilke verktøy som er
tilgjengelige, og hvilke inndata hvert verktøy forventer.

## Flere ressurser

- [Bygging av klienter i MCP](https://modelcontextprotocol.io/quickstart/client)

## Eksempler

- [Java-kalkulator](../samples/java/calculator/README.md)
- [.NET-kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkulator](../samples/javascript/README.md)
- [TypeScript-kalkulator](../samples/typescript/README.md)
- [Python-kalkulator](../../../../03-GettingStarted/samples/python)
- [Rust-kalkulator](../../../../03-GettingStarted/samples/rust)

## Hva nå?

- Neste: [Opprette en klient med en LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->