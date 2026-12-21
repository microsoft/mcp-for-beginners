# Opret en klient

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder. **Anslået tidsforbrug:** 45–90 minutter, eksklusive opsætning.
**Forudsætning:** [Din første server](../01-first-server/README.md).

**Forløb:** [Forrige: Første server](../01-first-server/README.md) |
[Næste: Klient med en LLM](../03-llm-client/README.md).

Klienter er brugerdefinerede programmer eller scripts, der kommunikerer direkte med en MCP-server for at anmode om ressourcer, værktøjer og prompts. I modsætning til inspektørværktøjet, som giver en grafisk grænseflade til interaktion med serveren, giver det at skrive sin egen klient mulighed for programmatisk og automatiseret interaktion. Det gør det muligt for udviklere at integrere MCP-funktioner i deres egne arbejdsgange, automatisere opgaver og bygge brugerdefinerede løsninger, der er skræddersyet til bestemte behov.

## Oversigt

Denne lektion introducerer begrebet klienter i Model Context Protocol- (MCP) økosystemet. Du lærer, hvordan du skriver din egen klient og får den til at oprette forbindelse til en MCP-server.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Forstå, hvad en klient kan gøre.
- Skrive din egen klient.
- Oprette forbindelse mellem klienten og en MCP-server og teste, at sidstnævnte fungerer som forventet.

## Hvad indgår i udviklingen af en klient?

For at skrive en klient skal du gøre følgende:

- **Importere de rigtige biblioteker**. Du bruger det samme bibliotek som før, men andre konstruktioner.
- **Oprette en klientinstans**. Det indebærer, at du opretter en klientinstans og forbinder den med den valgte transportmetode.
- **Beslutte, hvilke ressourcer der skal vises**. Din MCP-server indeholder ressourcer, værktøjer og prompts; du skal beslutte, hvilke af dem der skal vises.
- **Integrere klienten i et værtsprogram**. Når du kender serverens funktioner, skal du integrere den i værtsprogrammet, så den tilsvarende serverfunktion aktiveres, når en bruger indtaster en prompt eller en anden kommando.

Nu hvor vi på et overordnet niveau forstår, hvad vi skal til at gøre, kan vi se på et eksempel.

### Hvilken anmodning kommer først?

I `2026-07-28` findes der ikke noget `initialize` håndtryk og heller ikke noget påkrævet første kald.
Hver anmodning indeholder sin protokolversion og klientens funktioner i `_meta`,
så begge disse kan være gyldige første anmodninger:

| Første anmodning | Når klienten vælger den | Hvad serveren returnerer |
| --- | --- | --- |
| `server/discover` | Den vil kende de understøttede versioner og serverens funktioner, før den gør noget andet. | `supportedVersions`, funktioner og serveroplysninger. |
| `tools/list` (eller en hvilken som helst anden almindelig anmodning) | Den kender allerede den ønskede version. | Det almindelige resultat eller `-32022` med de understøttede versioner, hvis versionen er forkert. |

Servere SKAL implementere `server/discover`; klienter KAN kalde den. Flere af
eksemplerne nedenfor foretager først en forespørgsel om funktioner; det er et valg, som disse klienter træffer, ikke en
protokolregel. Trinnet `first-request-without-discovery` i
[3.17-trådtransskriptionen](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) viser, at
den anden rækkefølge fungerer med en rigtig server.

Hvis du vil øve dig med lokal kode og procesrettigheder, kan du prøve
[Python-øvelsen med stdio til kodeopslag](./solution/python/code-lookup/README.md).
Den bruger et midlertidigt arkiv og kræver hverken en model eller en cloudkonto.

### En eksempelklient

Lad os se på denne eksempelklient:

### TypeScript

Denne komplette klient køres fra `solution/typescript` efter `npm ci` og `npm run build`:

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

Klientens kode i arkivet `for...in` løkke udskriver ressourceindekser, ikke ressourcenavne.
Den udskriver ingen ressourceindekser, hvis serveren ikke angiver nogen konkrete
ressourcer; skabeloner vises separat.

## Øvelse: Skriv en klient

Som nævnt ovenfor tager vi os god tid til at forklare koden, og du er meget velkommen til at følge med og skrive koden selv.
Vælg ét sprog. De følgende kodestykker bygger videre på hinanden; i Python skal du
placere kodeeksemplet til visning og kald inde i den tilsluttede `async with`
blok, før den afsluttes. De linkede løsninger indeholder komplette filer.

### -1- Importér bibliotekerne

Importér klient- og transportbibliotekerne. Med **stdio**, starter en klient
en lokal server og udveksler meddelelser via dens standardinput og -output.
Se
[Streamable HTTP](../06-http-streaming/README.md)for en server, der hostes separat. Den ældre HTTP+SSE-
transport er forældet; brug den ikke i nye implementeringer.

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

I Java opretter du en klient, der forbinder til MCP-serveren fra den forrige øvelse. Brug den samme projektstruktur for Java Spring Boot fra [Kom godt i gang med MCP-serveren](../../../../03-GettingStarted/01-first-server/solution/java), og opret en ny Java-klasse med navnet `SDKClient` i mappen `src/main/java/com/microsoft/mcp/sample/client/` og tilføj følgende imports:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Du skal tilføje følgende afhængigheder til din `Cargo.toml` fil.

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

Derfra kan du importere de nødvendige biblioteker i klientkoden.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Lad os gå videre til instansieringen.

### -2- Instansiering af klient og transport

Vi skal oprette en instans af transporten og en af klienten:

#### TypeScript

Fastlås revisionen eksplicit. `connect()` udfører `server/discover`; hvis en server ikke tilbyder denne version, mislykkes kaldet i stedet for at skifte lydløst til en ældre version.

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

I dette eksempel `StdioServerParameters` identificerer serverprocessen.
`main` forbinder klienten, sender en forespørgsel om funktioner, validerer svaret
og overtager serverens annoncerede funktioner. Indgangspunktet køres `main`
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

I den foregående kode har vi:

- Importeret de nødvendige biblioteker.
- Oprettet en stdio-transport og en klient `mcpClient`. Sidstnævnte skal vi bruge til at vise og kalde funktioner på MCP-serveren.

Argumentet peger på en kompileret server-DLL. Byg det tilhørende
[serverprojekt](./solution/server/README.md) før du kører denne klient.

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

I den foregående kode har vi:

- Oprettet en main-metode, der konfigurerer en Streamable HTTP-transport, som peger på `http://localhost:8080`; den kommunikerer med serverens standard-MCP-endepunkt, `/mcp`.
- Oprettet en klientklasse, der tager transporten som en konstruktørparameter.
- Opret en synkron klient fra den officielle SDK's `io.modelcontextprotocol.modern` pakke, og find `2026-07-28`.
- Brug `HttpClientMcpTransport` til Streamable HTTP pr. anmodning uden ældre initialisering eller protokolsessioner.

#### Rust

Rust-klienten i arkivet starter serveren fra `03-GettingStarted/01-first-server/solution/rust`. Den bruger forespørgsler om funktioner med `2026-07-28` som sin eneste foretrukne version.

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

### -3- Vis serverens funktioner

Nu har vi en klient, der kan oprette forbindelse, når programmet køres. Den viser dog ikke dens funktioner endnu, så lad os gøre det nu:

#### TypeScript

Undersøg serverens annoncerede funktioner:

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

Her viser vi de tilgængelige ressourcer, `list_resources()` og værktøjer, `list_tools` og udskriver dem.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Ovenfor er et eksempel på, hvordan vi kan vise værktøjerne på serveren. For hvert værktøj udskriver vi derefter dets navn.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

I den foregående kode har vi:

- Kaldt `client.tools().list()` for at hente serverens værktøjer.
- Modtaget et `ListToolsResult` der indeholder oplysninger om alle værktøjer, herunder deres navne, beskrivelser og inputskemaer.

Protokollen definerer ikke længere `ping`. Hvis du skal kontrollere understøttelse af versioner eller funktioner, skal du kalde `server/discover`.

Fint, nu har vi registreret alle funktionerne. Spørgsmålet er så, hvornår vi bruger dem. Denne klient er ret enkel, i den forstand at vi selv skal kalde funktionerne, når vi vil bruge dem. I næste kapitel opretter vi en mere avanceret klient, der har adgang til sin egen store sprogmodel, LLM. Indtil videre kan vi se, hvordan vi kalder funktionerne på serveren:

#### Rust

I funktionen `main` skal du, efter at du har forbundet klienten, læse serveroplysningerne og vise nogle af dens funktioner. Der er ikke noget `initialize` håndtryk; hver anmodning indeholder sine egne protokolmetadata.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Kald funktioner

Når vi kalder funktionerne, skal vi sørge for at angive de rigtige argumenter og i nogle tilfælde navnet på den funktion, vi vil kalde.

#### TypeScript

Læs hilsenen, hent review-prompten, og kald addition:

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

I den foregående kode har vi:

- Kaldt en ressource ved navn `greeting` med `read_resource`.
- Kaldt et værktøj ved navn `add` med `call_tool`.

#### .NET

1. Lad os tilføje kode, der kalder et værktøj:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Her er kode til at håndtere resultatet, så det kan udskrives:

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

I den foregående kode har vi:

- Kaldt lommeregnerens værktøjer med den moderne SDK's `client.tool(...).arguments(...).call()` builder.
- Hvert værktøjskald angiver værktøjets navn og et `Map` sæt argumenter, som værktøjet kræver.
- Serverens værktøjer forventer bestemte parameternavne (som "a" og "b" til matematiske operationer).
- Resultater returneres som `CallToolResult` objekter, der indeholder svaret fra serveren.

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

### -5- Kør klienten

Kør klienten ved at skrive følgende kommando i terminalen:

#### TypeScript

Kør følgende fra `solution/typescript`:

```sh
npm ci
npm run build
npm run client
```

Klienten starter sit tilhørende `build/index.js` serverprogram; det er ikke nødvendigt at have en separat serverterminal åben.

#### Python

Gå til `solution/python`, følg dens
[installationsvejledning](./solution/python/README.md), og kør derefter:

```sh
python client.py
```

#### .NET

Byg det tilhørende [serverprojekt](./solution/server/README.md), og kør derefter
klienten fra `solution/dotnet`:

```sh
dotnet run
```

#### Java

Sørg først for, at din MCP-server kører på `http://localhost:8080`. Kør derefter klienten:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Alternativt kan du køre hele klientprojektet, der findes i løsningsmappen `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Gå til `solution/rust`, følg
[Rust-installationsvejledningen](./solution/rust/README.md), og kør derefter:

```bash
cargo fmt
cargo run
```

## Opgave

I denne opgave skal du bruge det, du har lært om at oprette en klient, til at udvikle din egen klient.

Her er en server, som du kan kalde fra klientkoden. Se, om du kan tilføje flere funktioner til serveren for at gøre den mere interessant.

### TypeScript

Brug denne aktuelle server til opgaven. Tilføj et værktøj, og udvid derefter den fastlåste klient, så den kalder det:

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

Se de officielle eksempler på, hvordan du tilføjer [prompts](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) og [ressourcer](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Se også dette link for at få mere at vide om, hvordan du kalder [prompts og ressourcer](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

I [det foregående afsnit](../../../../03-GettingStarted/01-first-server)lærte du, hvordan du opretter en enkel MCP-server med Rust. Du kan fortsætte med at bygge videre på den eller se dette link for flere Rust-baserede eksempler på MCP-servere: [Eksempler på MCP-servere](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Løsning

Mappen **solution** indeholder klientspecifikke løsninger for hvert sprog. Nogle starter en
lokal server, mens Java-klienten forbinder til en server, der allerede kører separat.
Funktionerne og opsætningen varierer; følg README-filen for dit sprog.

### 📁 Løsningsstruktur

Vælg et sprog i [løsningsoversigten](./solution/README.md). Hver løsning
har sine egne projektfiler og sin egen installationsvejledning. Mappen `solution/server` directory
indeholder en ekstra .NET-server.

### 🚀 Hvad hver løsning indeholder

Hver sprogspecifik løsning indeholder et projekt eller et script samt en README-fil
med vejledning til opsætning og kørsel.

### 📖 Brug af løsningerne

Følg README-filen for det valgte sprog for at installere afhængigheder, bygge og køre
klienten. **Eksempeloutput fra TypeScript** indeholder et promptobjekt og en hilsen
skabelonen, ressourceteksten og et værktøjsresultat. For eksempel:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Se følgende for komplet dokumentation og trinvise instruktioner: **[📖 Løsningsdokumentation](./solution/README.md)**

## 🎯 Komplette eksempler

Disse selvstændige eksempler illustrerer forskellige klienthandlinger. De
implementerer ikke alle de samme funktioner eller bruger den samme transport.

### Tilgængelige komplette eksempler

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java-klient, der bruger Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Komplet C# -klient, der bruger stdio-transport med automatisk serverstart |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript-klient, der demonstrerer værktøjer, en ressource og en prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynkron Python-klient, der følger sideinddelingsmarkører for at vise alle tilgængelige værktøjer |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Aktuel Rust-klient, der bruger Tokio til asynkrone handlinger |

**Hvad erstattede dette:** Den duplikerede Rust-oversigt blev fjernet, fordi den brugte
den forældede livscyklus og en ikkeeksisterende sti til en søsterserver. Brug den kørbare
[Rust-løsning](./solution/rust/README.md), som bruger moderne registrering.
Se [ændringsloggen fra 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
for det fjernede håndtryk.

### Kom godt i gang med komplette eksempler

1. **Vælg dit foretrukne sprog** fra tabellen ovenfor
2. **Gennemgå den komplette eksempelfil** for at forstå hele implementeringen
3. **Kør eksemplet** ved hjælp af [`complete_examples.md`](./complete_examples.md)
   eller Rust-løsningsvejledningen
4. **Tilpas og udvid** eksemplet til dit specifikke anvendelsesområde

Se følgende for detaljeret dokumentation om, hvordan du kører og tilpasser disse eksempler: **[📖 Dokumentation til komplette eksempler](./complete_examples.md)**

### 💡 Løsning kontra komplette eksempler

| **Løsningsmappe** | **Komplette eksempler** |
|--------------------|--------------------- |
| Fuld projektstruktur med buildfiler | Implementeringer i én fil |
| Klar til kørsel med afhængigheder | Fokuserede kodeeksempler |
| Sprogspecifikt projekt | Pædagogisk reference |
| Sprogspecifikke værktøjer | Sammenligning på tværs af sprog |

Begge tilgange er værdifulde – brug **løsningsmappen** til komplette projekter og de **komplette eksempler** til læring og som reference.

## Vigtigste pointer

De vigtigste pointer om klienter i dette kapitel er følgende:

- Kan bruges til både at finde og kalde funktioner på serveren.
- Kan starte en server, når den selv starter (som i dette kapitel) men klienter kan også oprette forbindelse til servere, der allerede kører.
- Er en god måde at afprøve serverens funktioner på sammen med alternativer som Inspector, der blev beskrevet i det foregående kapitel.

## Test din forståelse

Hvorfor skal man opliste værktøjer, før man kalder et af dem? Listen fortæller klienten, hvilke værktøjer der
er tilgængelige, og hvilke input hvert værktøj forventer.

## Yderligere ressourcer

- [Sådan bygger du klienter i MCP](https://modelcontextprotocol.io/quickstart/client)

## Eksempler

- [Java-beregner](../samples/java/calculator/README.md)
- [.NET-beregner](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-beregner](../samples/javascript/README.md)
- [TypeScript-beregner](../samples/typescript/README.md)
- [Python-beregner](../../../../03-GettingStarted/samples/python)
- [Rust-beregner](../../../../03-GettingStarted/samples/rust)

## Hvad er det næste

- Næste: [Oprettelse af en klient med en LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->