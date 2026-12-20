# Skapa en klient

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare. **Beräknad tid:** 45–90 minuter, exklusive installation.
**Förkunskaper:** [Din första server](../01-first-server/README.md).

**Lärstig:** [Föregående: Första servern](../01-first-server/README.md) |
[Nästa: Klient med en LLM](../03-llm-client/README.md).

Klienter är anpassade program eller skript som kommunicerar direkt med en MCP-server för att begära resurser, verktyg och promptar. Till skillnad från inspektionsverktyget, som tillhandahåller ett grafiskt gränssnitt för interaktion med servern, kan du genom att skriva en egen klient interagera programmässigt och automatiserat. Det gör det möjligt för utvecklare att integrera MCP-funktioner i sina egna arbetsflöden, automatisera uppgifter och bygga anpassade lösningar för specifika behov.

## Översikt

Den här lektionen introducerar begreppet klienter inom ekosystemet (MCP) . Du får lära dig att skriva en egen klient och ansluta den till en MCP-server.

## Lärandemål

När lektionen är slut kommer du att kunna:

- Förstå vad en klient kan göra.
- Skriva en egen klient.
- Ansluta klienten till en MCP-server och testa den för att säkerställa att servern fungerar som förväntat.

## Vad ingår i att skriva en klient?

För att skriva en klient behöver du göra följande:

- **Importera rätt bibliotek**. Du använder samma bibliotek som tidigare, men andra konstruktioner.
- **Skapa en klientinstans**. Det innebär att skapa en klientinstans och ansluta den med den valda transportmetoden.
- **Bestämma vilka resurser som ska listas**. MCP-servern innehåller resurser, verktyg och promptar. Du behöver bestämma vilka som ska listas.
- **Integrera klienten i ett värdprogram**. När du känner till serverns funktioner behöver du integrera dem i värdprogrammet, så att motsvarande serverfunktion anropas när en användare skriver en prompt eller ett annat kommando.

Nu när vi på en övergripande nivå förstår vad vi ska göra, ska vi titta på ett exempel.

### Vilken begäran kommer först?

I `2026-07-28` finns det ingen `initialize` handskakning och inget obligatoriskt första anrop.
Varje begäran innehåller sin protokollversion och klientfunktioner i `_meta`,
så båda följande begäranden kan komma först:

| Första begäran | När en klient väljer den | Vad servern returnerar |
| --- | --- | --- |
| `server/discover` | Den vill först få reda på vilka versioner som stöds och vilka serverfunktioner som finns, innan den gör något annat. | `supportedVersions`, funktioner och serverinformation. |
| `tools/list` (eller någon annan vanlig begäran) | Den vet redan vilken version den vill använda. | Det vanliga resultatet, eller `-32022` med de versioner som stöds om versionen är felaktig. |

Servrar MÅSTE implementera `server/discover`; klienter FÅR anropa den. Flera av
exemplen nedan gör först en upptäckt; det är ett val som dessa klienter gör, inte en
protokollregel. Steget `first-request-without-discovery` i
[3.17-trådtranskriptet](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) visar att den
andra ordningen fungerar mot en verklig server.

Om du vill öva med lokal kod och processbehörigheter kan du prova
[Python-övningen med kodsökning via stdio](./solution/python/code-lookup/README.md).
Den använder ett tillfälligt kodförråd och kräver varken en modell eller ett molnkonto.

### En klient som exempel

Nu ska vi titta på den här exempelklienten:

### TypeScript

Den här kompletta klienten körs från `solution/typescript` efter `npm ci` och `npm run build`:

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

Den incheckade klientens `for...in` loop skriver ut resursindex, inte resursnamn. Den skriver inte ut några resursindex när servern inte listar några konkreta
resurser; mallar listas separat.
resurser; mallar listas separat.

## Övning: Skriva en klient

Som nämnts ovan ska vi gå igenom koden i lugn och ro. Följ gärna med och skriv koden själv om du vill.
Välj ett språk. Följande kodavsnitt bygger vidare på varandra. För Python ska du
placera kodavsnitten för listning och anrop i den anslutna `async with`
blocket, innan det avslutas. De länkade lösningarna innehåller kompletta filer.

### -1- Importera biblioteken

Importera klient- och transportbiblioteken. Med **stdio**, startar en klient en
lokal server och utbyter meddelanden via standardinmatning och standardutmatning.
För en server som är separat värdbaserad, se
[Streamable HTTP](../06-http-streaming/README.md). Den äldre HTTP+SSE-
transporten är föråldrad; använd den inte i nya implementationer.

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

För Java skapar du en klient som ansluter till MCP-servern från den föregående övningen. Använd samma projektstruktur för Java Spring Boot som i [Kom igång med MCP-servern](../../../../03-GettingStarted/01-first-server/solution/java), skapa en ny Java-klass med namnet `SDKClient` i mappen `src/main/java/com/microsoft/mcp/sample/client/` och lägg till följande importer:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Du behöver lägga till följande beroenden i filen `Cargo.toml` .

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

Därefter kan du importera de bibliotek som behövs i klientkoden.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Nu går vi vidare till instansieringen.

### -2- Instansiera klient och transport

Vi behöver skapa en instans av transporten och en av klienten:

#### TypeScript

Ange revisionen uttryckligen. `connect()` utför `server/discover`; om en server inte erbjuder den här versionen misslyckas anropet i stället för att tyst byta till en äldre version.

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

I det här exemplet `StdioServerParameters` identifierar serverprocessen.
`main` ansluter klienten, skickar en upptäcktsbegäran, validerar svaret
och använder serverns annonserade funktioner. Startpunkten körs `main`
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

I föregående kod har vi:

- Importerat biblioteken som behövs.
- Skapat en stdio-transport och en klient `mcpClient`. Den senare använder vi för att lista och anropa funktioner på MCP-servern.

Argumentet pekar på en kompilerad server-DLL. Bygg det intilliggande
[serverprojektet](./solution/server/README.md) innan du kör den här klienten.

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

I föregående kod har vi:

- Skapat en main-metod som konfigurerar en Streamable HTTP-transport riktad mot `http://localhost:8080`; den kommunicerar med serverns förvalda MCP-slutpunkt, `/mcp`.
- Skapat en klientklass som tar transporten som en konstruktorparameter.
- Skapa en synkron klient från det officiella SDK:ts paket `io.modelcontextprotocol.modern` och utför upptäckt med `2026-07-28`.
- Använd `HttpClientMcpTransport` för Streamable HTTP per begäran, utan äldre initiering eller protokollsessioner.

#### Rust

Den incheckade Rust-klienten startar servern från `03-GettingStarted/01-first-server/solution/rust`. Den använder upptäckt med `2026-07-28` som sin enda föredragna version.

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

### -3- Lista serverfunktionerna

Nu har vi en klient som kan ansluta när programmet körs. Men den listar faktiskt inte serverns funktioner, så det gör vi nu:

#### TypeScript

Granska serverns annonserade funktioner:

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

Här listar vi de tillgängliga resurserna, `list_resources()` och verktygen, `list_tools` och skriver ut dem.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Ovan visas ett exempel på hur vi kan lista verktygen på servern. Därefter skriver vi ut namnet på varje verktyg.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

I föregående kod har vi:

- Anropat `client.tools().list()` för att hämta serverns verktyg.
- Tagit emot ett `ListToolsResult` som innehåller information om alla verktyg, inklusive deras namn, beskrivningar och indatascheman.

Protokollet definierar inte längre `ping`. Om du behöver kontrollera versionsstöd eller funktioner ska du anropa `server/discover`.

Utmärkt, nu har vi hämtat alla funktioner. Frågan är då när vi använder dem. Den här klienten är ganska enkel, i den meningen att vi uttryckligen måste anropa funktionerna när vi vill använda dem. I nästa kapitel skapar vi en mer avancerad klient som har tillgång till sin egen stora språkmodell, en LLM. Men först ska vi se hur vi kan anropa serverns funktioner:

#### Rust

I funktionen `main` läser du serverinformationen och listar några av dess funktioner när du har anslutit klienten. Det finns ingen `initialize` handskakning; varje begäran innehåller sina egna protokollmetadata.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Anropa funktioner

För att anropa funktionerna måste vi ange rätt argument och i vissa fall namnet på det vi försöker anropa.

#### TypeScript

Läs hälsningen, hämta granskningsprompten och anropa addition:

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

I föregående kod har vi:

- Anropat en resurs som heter `greeting` med `read_resource`.
- Anropat ett verktyg som heter `add` med `call_tool`.

#### .NET

1. Lägg till kod för att anropa ett verktyg:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Så här hanterar du resultatet och skriver ut det:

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

I föregående kod har vi:

- Anropat kalkylatorverktyg med det moderna SDK:ts `client.tool(...).arguments(...).call()` builder.
- Varje verktygsanrop anger verktygsnamnet och ett `Map` med de argument som verktyget kräver.
- Serververktygen förväntar sig specifika parameternamn, (till exempel "a" och "b" för matematiska operationer.).
- Resultaten returneras som `CallToolResult` objekt som innehåller svaret från servern.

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

### -5- Kör klienten

Skriv följande kommando i terminalen för att köra klienten:

#### TypeScript

Från `solution/typescript`kör du:

```sh
npm ci
npm run build
npm run client
```

Klienten startar det intilliggande `build/index.js` serverprojektet; du behöver inte öppna en separat serverterminal.

#### Python

Från `solution/python`följer du dess
[installationsanvisningar](./solution/python/README.md)och kör sedan:

```sh
python client.py
```

#### .NET

Bygg det intilliggande [serverprojektet](./solution/server/README.md)och kör sedan
klienten från `solution/dotnet`:

```sh
dotnet run
```

#### Java

Kontrollera först att MCP-servern körs på `http://localhost:8080`. Kör sedan klienten:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Alternativt kan du köra hela klientprojektet som finns i lösningsmappen `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Från `solution/rust`följer du
[Rust-installationsguiden](./solution/rust/README.md)och kör sedan:

```bash
cargo fmt
cargo run
```

## Uppgift

I den här uppgiften använder du det du har lärt dig om att skapa en klient för att skapa en egen klient.

Här är en server som du kan anropa med klientkoden. Se om du kan lägga till fler funktioner på servern för att göra den mer intressant.

### TypeScript

Använd den här servern för uppgiften. Lägg till ett verktyg och utöka sedan den versionslåsta klienten så att den anropar det:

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

Se de officiella exemplen på hur du lägger till [promptar](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) och [resurser](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Se också den här länken för information om hur du anropar [promptar och resurser](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

I [föregående avsnitt](../../../../03-GettingStarted/01-first-server)lärde du dig att skapa en enkel MCP-server med Rust. Du kan fortsätta bygga vidare på den eller titta på den här länken för fler Rust-baserade exempel på MCP-servrar: [Exempel på MCP-servrar](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Lösning

Mappen **solution** innehåller klienter för olika språk. Vissa startar en
lokal server, medan Java-klienten ansluter till en separat server som redan körs.
Funktioner och installation skiljer sig åt; följ README-filen för ditt språk.

### 📁 Lösningens struktur

Välj ett språk i [lösningsindexet](./solution/README.md). Varje lösning har
sina egna projektfiler och installationsguide. Katalogen `solution/server` directory
innehåller en ytterligare .NET-server.

### 🚀 Vad varje lösning innehåller

Varje språkspecifik lösning innehåller ett projekt eller skript samt en README-fil
med instruktioner för installation och körning.

### 📖 Använda lösningarna

Följ README-filen för det valda språket för att installera beroenden, bygga och köra
klienten. **Exempelutdata för TypeScript** innehåller ett promptobjekt och en hälsning
malltexten, resurstexten och ett verktygsresultat. Till exempel:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Se följande för fullständig dokumentation och steg-för-steg-instruktioner: **[📖 Lösningsdokumentation](./solution/README.md)**

## 🎯 Fullständiga exempel

Dessa fristående exempel illustrerar olika klientåtgärder. De implementerar inte
alla samma funktioner och använder inte samma transport.

### Tillgängliga fullständiga exempel

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java-klient som använder Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Fullständig C# -klient som använder stdio-transport med automatisk serverstart |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript-klient som demonstrerar verktyg, en resurs och en prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynkron Python-klient som följer sidnumreringsmarkörer för att lista alla tillgängliga verktyg |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Aktuell Rust-klient som använder Tokio för asynkrona åtgärder |

**Vad som ersatte detta:** Den dubbla Rust-listningen togs bort eftersom den använde
den äldre livscykeln och en syskonserversökväg som inte finns. Använd den körbara
[Rust-lösningen](./solution/rust/README.md), som väljer modern upptäckt.
Se [ändringsloggen från 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
om den borttagna handskakningen.

### Kom igång med fullständiga exempel

1. **Välj önskat språk** i tabellen ovan
2. **Granska den fullständiga exempelfilen** för att förstå hela implementeringen
3. **Kör exemplet** med [`complete_examples.md`](./complete_examples.md)
   eller Rust-lösningsguiden
4. **Ändra och utöka** exemplet för ditt specifika användningsfall

Se följande för detaljerad dokumentation om hur du kör och anpassar dessa exempel: **[📖 Dokumentation för fullständiga exempel](./complete_examples.md)**

### 💡 Lösning jämfört med fullständiga exempel

| **Lösningsmapp** | **Fullständiga exempel** |
|--------------------|--------------------- |
| Fullständig projektstruktur med byggfiler | Implementeringar i en enda fil |
| Körklara med beroenden | Fokuserade kodexempel |
| Språkspecifikt projekt | Pedagogisk referens |
| Språkspecifika verktyg | Jämförelse mellan språk |

Båda tillvägagångssätten är värdefulla – använd **lösningsmappen** för fullständiga projekt och **de fullständiga exemplen** för lärande och referens.

## Viktigaste punkterna

Det här är kapitlets viktigaste punkter om klienter:

- Kan användas både för att upptäcka och anropa funktioner på servern.
- Kan starta en server samtidigt som den själv startar ((som i det här kapitlet)) men klienter kan också ansluta till servrar som redan körs.
- Är ett utmärkt sätt att testa serverfunktioner jämfört med alternativ som Inspector, vilket beskrevs i föregående kapitel.

## Kontrollera vad du har lärt dig

Varför listar man verktyg innan man anropar ett? Listan talar om för klienten vilka verktyg som
är tillgängliga och vilken indata varje verktyg förväntar sig.

## Ytterligare resurser

- [Bygga klienter i MCP](https://modelcontextprotocol.io/quickstart/client)

## Exempel

- [Java-kalkylator](../samples/java/calculator/README.md)
- [.NET-kalkylator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkylator](../samples/javascript/README.md)
- [TypeScript-kalkylator](../samples/typescript/README.md)
- [Python-kalkylator](../../../../03-GettingStarted/samples/python)
- [Rust-kalkylator](../../../../03-GettingStarted/samples/rust)

## Nästa steg

- Nästa: [Skapa en klient med en LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->