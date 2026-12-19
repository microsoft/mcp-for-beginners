# Een client maken

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner. **Geschatte tijd:** 45–90 minuten, exclusief installatie.
**Vereiste voorkennis:** [Je eerste server](../01-first-server/README.md).

**Leertraject:** [Vorige: Eerste server](../01-first-server/README.md) |
[Volgende: Client met een LLM](../03-llm-client/README.md).

Clients zijn aangepaste applicaties of scripts die rechtstreeks communiceren met een MCP-server om resources, tools en prompts op te vragen. In tegenstelling tot de inspector-tool, die een grafische interface biedt om met de server te communiceren, kun je met een zelfgeschreven client programmatisch en geautomatiseerd te werk gaan. Zo kunnen ontwikkelaars MCP-mogelijkheden in hun eigen workflows integreren, taken automatiseren en aangepaste oplossingen bouwen die op specifieke behoeften zijn afgestemd.

## Overzicht

Deze les introduceert het concept van clients binnen het (MCP) ecosysteem. Je leert hoe je je eigen client schrijft en deze verbinding laat maken met een MCP-server.

## Leerdoelen

Na afloop van deze les kun je:

- Begrijpen wat een client kan doen.
- Je eigen client schrijven.
- De client met een MCP-server verbinden en testen om er zeker van te zijn dat deze naar verwachting werkt.

## Wat komt er kijken bij het schrijven van een client?

Om een client te schrijven, moet je het volgende doen:

- **De juiste bibliotheken importeren**. Je gebruikt dezelfde bibliotheek als hiervoor, maar andere constructies.
- **Een client instantiëren**. Dit houdt in dat je een clientinstantie maakt en deze verbindt met de gekozen transportmethode.
- **Bepalen welke resources je wilt weergeven**. Je MCP-server bevat resources, tools en prompts; je moet bepalen welke je wilt weergeven.
- **De client integreren in een hostapplicatie**. Zodra je de mogelijkheden van de server kent, moet je deze in je hostapplicatie integreren, zodat de overeenkomstige serverfunctie wordt aangeroepen wanneer een gebruiker een prompt of een andere opdracht invoert.

Nu we op hoofdlijnen begrijpen wat we gaan doen, bekijken we hierna een voorbeeld.

### Welk verzoek komt als eerste?

In `2026-07-28` is er geen `initialize` handshake en er is geen verplichte eerste aanroep.
Elk verzoek bevat de protocolversie en de mogelijkheden van de client in `_meta`,
dus beide onderstaande verzoeken kunnen als eerste worden verstuurd:

| Eerste verzoek | Wanneer een client hiervoor kiest | Wat de server retourneert |
| --- | --- | --- |
| `server/discover` | De client wil eerst de ondersteunde versies en servermogelijkheden opvragen voordat hij iets anders doet. | `supportedVersions`, mogelijkheden en serverinformatie. |
| `tools/list` (of een ander gewoon verzoek) | De client weet al welke versie hij wil gebruiken. | Het gewone resultaat, of `-32022` met de ondersteunde versies als de versie onjuist is. |

Servers MOETEN `server/discover`implementeren; clients MOGEN deze aanroepen. In verschillende
voorbeelden hieronder wordt eerst informatie opgevraagd; dat is een keuze van die clients, geen
protocolregel. De `first-request-without-discovery` stap in het
[3.17-wiretranscript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) bewijst dat de
andere volgorde ook met een echte server werkt.

Probeer voor optionele oefeningen met lokale code en procesmachtigingen de
[Python-oefening voor het opzoeken van code via stdio](./solution/python/code-lookup/README.md).
Deze gebruikt een wegwerp-repository en vereist geen model- of cloudaccount.

### Een voorbeeldclient

Laten we deze voorbeeldclient bekijken:

### TypeScript

Deze volledige client wordt uitgevoerd vanuit `solution/typescript` na `npm ci` en `npm run build`:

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

De client in de repository `for...in` lus geeft resource-indexen weer, geen resourcenamen. Er worden geen resource-indexen weergegeven wanneer de server geen concrete
resources vermeldt; templates worden afzonderlijk weergegeven.
Vergeet niet dat de server mogelijk geen concrete resources heeft, maar wel templates.

## Oefening: Een client schrijven

Zoals hierboven gezegd, nemen we de tijd om de code uit te leggen. Schrijf vooral mee als je wilt.
Kies één taal. De volgende codefragmenten bouwen op elkaar voort. Plaats voor Python
de fragmenten voor het weergeven en aanroepen binnen het verbonden `async with`
blok, voordat dit wordt afgesloten. De oplossingen via de links bevatten volledige bestanden.

### -1- De bibliotheken importeren

Importeer de client- en transportbibliotheken. Met **stdio**, start een client een
lokale server en wisselt berichten uit via de standaardinvoer en -uitvoer.
Bekijk voor een afzonderlijk gehoste server
[Streamable HTTP](../06-http-streaming/README.md). Het oudere HTTP+SSE-
transport is verouderd; gebruik het niet voor nieuwe implementaties.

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

Voor Java maak je een client die verbinding maakt met de MCP-server uit de vorige oefening. Gebruik dezelfde Java Spring Boot-projectstructuur als in [Aan de slag met een MCP-server](../../../../03-GettingStarted/01-first-server/solution/java), maak een nieuwe Java-klasse met de naam `SDKClient` in de `src/main/java/com/microsoft/mcp/sample/client/` map en voeg de volgende imports toe:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Je moet de volgende afhankelijkheden toevoegen aan je `Cargo.toml` bestand.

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

Daarna kun je de benodigde bibliotheken in je clientcode importeren.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Laten we verdergaan met het instantiëren.

### -2- De client en het transport instantiëren

We moeten een instantie van het transport en een instantie van onze client maken:

#### TypeScript

Leg de revisie expliciet vast. `connect()` voert `server/discover`uit; als een server deze versie niet aanbiedt, mislukt de verbinding in plaats van stilzwijgend terug te vallen op een oudere versie.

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

In dit voorbeeld `StdioServerParameters` identificeert het serverproces.
`main` maakt verbinding met de client, verstuurt een ontdekkingsverzoek, valideert het antwoord
en neemt de door de server aangekondigde mogelijkheden over. Het startpunt wordt uitgevoerd `main`
met `asyncio.run`.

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

In de bovenstaande code hebben we:

- De benodigde bibliotheken geïmporteerd.
- Een stdio-transport gemaakt en een client aangemaakt `mcpClient`. Die gebruiken we om functies van de MCP-server weer te geven en aan te roepen.

Het argument verwijst naar een gecompileerde server-DLL. Bouw eerst het naastgelegen
[serverproject](./solution/server/README.md) voordat je deze client uitvoert.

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

In de bovenstaande code hebben we:

- Een main-methode gemaakt die een Streamable HTTP-transport instelt dat verwijst naar `http://localhost:8080`; dit maakt verbinding met het standaard MCP-eindpunt van de server, `/mcp`.
- Een clientklasse gemaakt die het transport als constructorparameter accepteert.
- Een synchrone client aangemaakt met het `io.modelcontextprotocol.modern` -pakket van de officiële SDK en de mogelijkheden ontdekt `2026-07-28`.
- Gebruik `HttpClientMcpTransport` voor Streamable HTTP per verzoek, zonder verouderde initialisatie of protocolsessies.

#### Rust

De Rust-client in de repository start de server vanuit `03-GettingStarted/01-first-server/solution/rust`. Deze gebruikt ontdekking met `2026-07-28` als enige voorkeursversie.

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

### -3- De serverfuncties weergeven

We hebben nu een client die verbinding kan maken wanneer het programma wordt uitgevoerd. De functies ervan worden echter nog niet weergegeven; dat doen we nu:

#### TypeScript

Bekijk de functies die de server heeft aangekondigd:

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

Hier geven we de beschikbare resources `list_resources()` en tools weer `list_tools` en drukken we ze af.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Hierboven staat een voorbeeld van hoe we de tools op de server kunnen weergeven. Vervolgens drukken we voor elke tool de naam af.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

In de bovenstaande code hebben we:

- Aangeroepen `client.tools().list()` om de tools van de server op te vragen.
- Een `ListToolsResult` ontvangen met informatie over alle tools, waaronder hun namen, beschrijvingen en invoerschema's.

Het protocol definieert niet langer `ping`. Als je de ondersteuning voor versies of mogelijkheden wilt controleren, roep je `server/discover`.

aan. Mooi, nu hebben we alle functies opgehaald. Maar wanneer gebruiken we ze? Deze client is vrij eenvoudig: we moeten de functies expliciet aanroepen wanneer we ze willen gebruiken. In het volgende hoofdstuk maken we een geavanceerdere client die toegang heeft tot een eigen groot taalmodel (LLM). Laten we voorlopig bekijken hoe we de functies op de server kunnen aanroepen:

#### Rust

Voer in de `main` functie, nadat je de client hebt verbonden, de serverinformatie uit en geef enkele functies weer. Er is geen `initialize` handshake; elk verzoek bevat eigen protocolmetadata.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Functies aanroepen

Om functies aan te roepen, moeten we de juiste argumenten opgeven en in sommige gevallen de naam van de functie die we willen aanroepen.

#### TypeScript

Lees de begroeting, haal de beoordelingsprompt op en roep de optelfunctie aan:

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

In de bovenstaande code hebben we:

- Een resource aangeroepen met de naam `greeting` met `read_resource`.
- Een tool aangeroepen met de naam `add` met `call_tool`.

#### .NET

1. Laten we code toevoegen om een tool aan te roepen:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Zo druk je het resultaat af met code die het afhandelt:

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

In de bovenstaande code hebben we:

- Calculator-tools aangeroepen met de `client.tool(...).arguments(...).call()` builder van de moderne SDK.
- Bij elke toolaanroep worden de toolnaam en een `Map` met de door die tool vereiste argumenten opgegeven.
- De servertools verwachten specifieke parameternamen, (zoals "a" en "b" voor wiskundige bewerkingen.).
- Resultaten worden geretourneerd als `CallToolResult` objecten met het antwoord van de server.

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

### -5- De client uitvoeren

Voer de volgende opdracht in de terminal in om de client uit te voeren:

#### TypeScript

Voer vanuit `solution/typescript`het volgende uit:

```sh
npm ci
npm run build
npm run client
```

De client start de naastgelegen `build/index.js` server; je hoeft de server niet in een aparte terminal te starten.

#### Python

Voer vanuit `solution/python`de
[installatie-instructies](./solution/python/README.md)uit en voer daarna het volgende uit:

```sh
python client.py
```

#### .NET

Bouw het naastgelegen [serverproject](./solution/server/README.md)en voer vervolgens
de client uit vanuit `solution/dotnet`:

```sh
dotnet run
```

#### Java

Zorg eerst dat je MCP-server actief is op `http://localhost:8080`. Voer daarna de client uit:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Je kunt ook het volledige clientproject uitvoeren dat in de map met oplossingen staat. `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Volg vanuit `solution/rust`de
[Rust-installatiehandleiding](./solution/rust/README.md)en voer daarna het volgende uit:

```bash
cargo fmt
cargo run
```

## Opdracht

In deze opdracht pas je toe wat je hebt geleerd over het maken van een client, maar maak je er zelf een.

Hier is een server die je via je clientcode kunt aanroepen. Kijk of je meer functies aan de server kunt toevoegen om deze interessanter te maken.

### TypeScript

Gebruik deze bestaande server voor de opdracht. Voeg een tool toe en breid vervolgens de vastgezette client uit zodat deze de tool aanroept:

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

Bekijk de officiële voorbeelden voor het toevoegen van [prompts](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) en [resources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Bekijk ook deze link voor informatie over het aanroepen van [prompts en resources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

In de [vorige sectie](../../../../03-GettingStarted/01-first-server)heb je geleerd hoe je een eenvoudige MCP-server met Rust maakt. Je kunt daarop voortbouwen of deze link bekijken voor meer voorbeelden van MCP-servers in Rust: [Voorbeelden van MCP-servers](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Oplossing

De **map met oplossingen** bevat clientspecifieke oplossingen per taal. Sommige starten een
lokale server, terwijl de Java-client verbinding maakt met een afzonderlijk gestarte server.
De mogelijkheden en installatie verschillen; volg de README voor jouw taal.

### 📁 Structuur van de oplossing

Kies een taal in de [oplossingsindex](./solution/README.md). Elke oplossing heeft
eigen projectbestanden en installatiehandleiding. De `solution/server` map
bevat een extra .NET-server.

### 🚀 Wat elke oplossing bevat

Elke taalspecifieke oplossing bevat een project of script en een README
met instructies voor de installatie en uitvoering.

### 📖 De oplossingen gebruiken

Volg de README voor de gekozen taal om afhankelijkheden te installeren en de client te bouwen en uit te voeren
. **Voorbeelduitvoer van TypeScript** bevat een promptobject en een begroeting
template, de resourcet tekst en een toolresultaat. Bijvoorbeeld:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Raadpleeg voor volledige documentatie en stapsgewijze instructies: **[📖 Oplossingsdocumentatie](./solution/README.md)**

## 🎯 Volledige voorbeelden

Deze zelfstandige voorbeelden laten verschillende clientbewerkingen zien. Ze
implementeren niet allemaal dezelfde functies en gebruiken niet allemaal hetzelfde transport.

### Beschikbare volledige voorbeelden

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java-client die Streamable HTTP gebruikt |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Volledige C# -client die stdio-transport gebruikt met automatisch starten van de server |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript-client die tools, een resource en een prompt demonstreert |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynchrone Python-client die paginatiecursors volgt om alle beschikbare tools weer te geven |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Huidige Rust-client die Tokio gebruikt voor asynchrone bewerkingen |

**Wat hiervoor in de plaats kwam:** De dubbele Rust-vermelding is verwijderd omdat deze gebruikmaakte van
de verouderde levenscyclus en een niet-bestaand serverpad naast de oplossing. Gebruik de uitvoerbare
[Rust-oplossing](./solution/rust/README.md), die moderne discovery selecteert.
Bekijk de [wijzigingslog van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
voor de verwijderde handshake.

### Aan de slag met volledige voorbeelden

1. **Kies de taal van je voorkeur** uit de bovenstaande tabel
2. **Bekijk het volledige voorbeeldbestand** om de volledige implementatie te begrijpen
3. **Voer het voorbeeld uit** met behulp van [`complete_examples.md`](./complete_examples.md)
   of de Rust-oplossingsgids
4. **Pas aan en breid uit** het voorbeeld voor je specifieke gebruikssituatie

Raadpleeg voor gedetailleerde documentatie over het uitvoeren en aanpassen van deze voorbeelden: **[📖 Documentatie over volledige voorbeelden](./complete_examples.md)**

### 💡 Oplossing versus volledige voorbeelden

| **Oplossingsmap** | **Volledige voorbeelden** |
|--------------------|--------------------- |
| Volledige projectstructuur met buildbestanden | Implementaties in één bestand |
| Direct uitvoerbaar met afhankelijkheden | Gerichte codevoorbeelden |
| Taalgebonden project | Educatieve naslag |
| Taalgebonden tooling | Vergelijking tussen talen |

Beide benaderingen zijn waardevol: gebruik de **oplossingsmap** voor volledige projecten en de **volledige voorbeelden** om te leren en als naslag.

## Belangrijkste punten

De belangrijkste punten van dit hoofdstuk over clients zijn de volgende:

- Kunnen worden gebruikt om functies op de server te ontdekken en aan te roepen.
- Kunnen een server starten terwijl ze zelf opstarten (zoals in dit hoofdstuk) maar clients kunnen ook verbinding maken met servers die al actief zijn.
- Zijn een uitstekende manier om servermogelijkheden uit te proberen naast alternatieven zoals de Inspector, zoals beschreven in het vorige hoofdstuk.

## Controleer je begrip

Waarom moet je tools weergeven voordat je er een aanroept? De lijst vertelt de client welke tools
beschikbaar zijn en welke invoer elke tool verwacht.

## Aanvullende bronnen

- [Clients bouwen in MCP](https://modelcontextprotocol.io/quickstart/client)

## Voorbeelden

- [Java-rekenmachine](../samples/java/calculator/README.md)
- [.NET-rekenmachine](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-rekenmachine](../samples/javascript/README.md)
- [TypeScript-rekenmachine](../samples/typescript/README.md)
- [Python-rekenmachine](../../../../03-GettingStarted/samples/python)
- [Rust-rekenmachine](../../../../03-GettingStarted/samples/rust)

## Wat nu?

- Volgende: [Een client maken met een LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->