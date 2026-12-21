# Einen Client erstellen

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger. **Geschätzter Zeitaufwand:** 45–90 Minuten, ohne Einrichtung.
**Voraussetzung:** [Dein erster Server](../01-first-server/README.md).

**Lernpfad:** [Zurück: Erster Server](../01-first-server/README.md) |
[Weiter: Client mit einem LLM](../03-llm-client/README.md).

Clients sind benutzerdefinierte Anwendungen oder Skripte, die direkt mit einem MCP-Server kommunizieren, um Ressourcen, Tools und Prompts anzufordern. Anders als das Inspector-Tool, das eine grafische Oberfläche für die Interaktion mit dem Server bereitstellt, ermöglicht das Schreiben eines eigenen Clients programmgesteuerte und automatisierte Interaktionen. So können Entwickler MCP-Funktionen in ihre eigenen Arbeitsabläufe integrieren, Aufgaben automatisieren und maßgeschneiderte Lösungen für bestimmte Anforderungen erstellen.

## Übersicht

Diese Lektion führt das Konzept von Clients innerhalb des Model Context Protocol (MCP) Ökosystems ein. Du lernst, wie du einen eigenen Client schreibst und ihn mit einem MCP-Server verbindest.

## Lernziele

Am Ende dieser Lektion kannst du:

- verstehen, was ein Client tun kann.
- einen eigenen Client schreiben.
- den Client mit einem MCP-Server verbinden und testen, um sicherzustellen, dass dieser wie erwartet funktioniert.

## Was gehört zum Schreiben eines Clients?

Um einen Client zu schreiben, musst du Folgendes tun:

- **Die richtigen Bibliotheken importieren**. Du verwendest dieselbe Bibliothek wie zuvor, aber andere Konstrukte.
- **Einen Client instanziieren**. Dazu erstellst du eine Clientinstanz und verbindest sie mit der gewählten Transportmethode.
- **Entscheiden, welche Ressourcen aufgelistet werden sollen**. Dein MCP-Server enthält Ressourcen, Tools und Prompts. Du musst entscheiden, welche davon aufgelistet werden sollen.
- **Den Client in eine Hostanwendung integrieren**. Sobald du die Funktionen des Servers kennst, musst du ihn in deine Hostanwendung integrieren, damit beim Eingeben eines Prompts oder eines anderen Befehls durch einen Benutzer die entsprechende Serverfunktion aufgerufen wird.

Nachdem wir nun grob verstanden haben, was wir vorhaben, sehen wir uns als Nächstes ein Beispiel an.

### Welche Anfrage kommt zuerst?

In `2026-07-28` gibt es keinen `initialize` Handshake und keinen erforderlichen ersten Aufruf.
Jede Anfrage enthält ihre Protokollversion und die Clientfunktionen in `_meta`,
Daher sind beide folgenden Anfragen als erste Anfrage gültig:

| Erste Anfrage | Wann ein Client sie auswählt | Was der Server zurückgibt |
| --- | --- | --- |
| `server/discover` | Er möchte die unterstützten Versionen und Serverfunktionen kennen, bevor er etwas anderes tut. | `supportedVersions`, Funktionen und Serverinformationen. |
| `tools/list` (oder eine andere gewöhnliche Anfrage) | Er weiß bereits, welche Version er verwenden möchte. | Das gewöhnliche Ergebnis oder `-32022` mit den unterstützten Versionen, falls die Version falsch ist. |

Server MÜSSEN Folgendes implementieren: `server/discover`; Clients KÖNNEN diese Funktion aufrufen. In mehreren der
folgenden Beispiele wird zuerst eine Erkennung durchgeführt; das ist eine Entscheidung dieser Clients und keine
Protokollregel. Der `first-request-without-discovery` Schritt im
[3.17-Wire-Transkript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) beweist, dass auch die
andere Reihenfolge mit einem echten Server funktioniert.

Wenn du optional mit lokalem Code und Prozessberechtigungen üben möchtest, probiere die
[Python-Übung zur Code-Suche über stdio](./solution/python/code-lookup/README.md).
Sie verwendet ein entbehrliches Repository und erfordert weder ein Modell noch ein Cloud-Konto.

### Ein Beispiel-Client

Sehen wir uns diesen Beispiel-Client an:

### TypeScript

Dieser vollständige Client wird ausgeführt von `solution/typescript` nach `npm ci` und `npm run build`:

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

Die eingecheckte Version des Clients gibt in ihrer `for...in` Schleife Ressourcenindizes aus, keine Ressourcennamen. Wenn der Server keine konkreten
Ressourcen auflistet, werden keine Ressourcenindizes ausgegeben; Vorlagen werden separat aufgelistet.
Ressourcen.

## Übung: Einen Client schreiben

Wie bereits erwähnt, nehmen wir uns Zeit, den Code zu erklären. Und natürlich kannst du gern mitprogrammieren.
Wähle eine Sprache. Die folgenden Codeausschnitte bauen aufeinander auf. Für Python
fügst du die Codeabschnitte zur Auflistung und zum Aufruf in den verbundenen `async with`
Block ein, bevor dieser beendet wird. Die verlinkten Lösungen enthalten vollständige Dateien.

### -1- Bibliotheken importieren

Importiere die Client- und Transportbibliotheken. Mit **stdio**, startet ein Client einen
lokalen Server und tauscht Nachrichten über dessen Standardeingabe und -ausgabe aus.
Informationen zu einem separat gehosteten Server findest du unter
[Streamable HTTP](../06-http-streaming/README.md). Der ältere HTTP+SSE-
Transport ist veraltet; verwende ihn nicht für neue Implementierungen.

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

Für Java erstellst du einen Client, der sich mit dem MCP-Server aus der vorherigen Übung verbindet. Verwende dieselbe Java-Spring-Boot-Projektstruktur aus [Erste Schritte mit dem MCP-Server](../../../../03-GettingStarted/01-first-server/solution/java)und erstelle eine neue Java-Klasse namens `SDKClient` im Ordner `src/main/java/com/microsoft/mcp/sample/client/` und füge die folgenden Imports hinzu:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Füge die folgenden Abhängigkeiten zu deiner `Cargo.toml` Datei hinzu.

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

Anschließend kannst du die benötigten Bibliotheken in deinen Client-Code importieren.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Weiter geht es mit der Instanziierung.

### -2- Client und Transport instanziieren

Wir müssen eine Instanz des Transports und eine Instanz unseres Clients erstellen:

#### TypeScript

Lege die Revision explizit fest. `connect()` führt `server/discover`aus; schlägt ein Server fehl, der diese Version nicht anbietet, statt stillschweigend auf eine ältere Version zurückzugreifen.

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

In diesem Beispiel `StdioServerParameters` wird der Serverprozess angegeben.
`main` verbindet den Client, sendet eine Erkennungsanfrage, validiert die Antwort
und übernimmt die vom Server angekündigten Funktionen. Der Einstiegspunkt wird `main`
mit `asyncio.run`.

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

Im vorherigen Code haben wir:

- die benötigten Bibliotheken importiert.
- einen stdio-Transport erstellt und einen Client angelegt `mcpClient`. Letzteren verwenden wir, um Funktionen des MCP-Servers aufzulisten und aufzurufen.

Das Argument verweist auf eine kompilierte Server-DLL. Erstelle zuerst das danebenliegende
[Serverprojekt](./solution/server/README.md) , bevor du diesen Client ausführst.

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

Im vorherigen Code haben wir:

- eine Main-Methode erstellt, die einen Streamable-HTTP-Transport einrichtet, der auf `http://localhost:8080`verweist; er kommuniziert mit dem standardmäßigen MCP-Endpunkt des Servers. `/mcp`.
- eine Clientklasse erstellt, die den Transport als Konstruktorparameter entgegennimmt.
- einen synchronen Client aus dem `io.modelcontextprotocol.modern` Paket des offiziellen SDKs erstellt und die Erkennung durchgeführt. `2026-07-28`.
- Verwende `HttpClientMcpTransport` für Streamable HTTP pro Anfrage, ohne veraltete Initialisierung oder Protokollsitzungen.

#### Rust

Der eingecheckte Rust-Client startet den Server aus `03-GettingStarted/01-first-server/solution/rust`. Er verwendet die Erkennung mit `2026-07-28` als einziger bevorzugter Version.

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

### -3- Serverfunktionen auflisten

Jetzt haben wir einen Client, der sich verbinden kann, wenn das Programm ausgeführt wird. Allerdings listet er die Funktionen noch nicht auf. Das machen wir als Nächstes:

#### TypeScript

Untersuche die vom Server angekündigten Funktionen:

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

Hier listen wir die verfügbaren Ressourcen, `list_resources()` sowie Tools auf `list_tools` und geben sie aus.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Oben siehst du ein Beispiel dafür, wie wir die Tools auf dem Server auflisten können. Anschließend geben wir für jedes Tool seinen Namen aus.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Im vorherigen Code haben wir:

- aufgerufen, `client.tools().list()` um die Tools des Servers abzurufen.
- ein `ListToolsResult` erhalten, das Informationen zu allen Tools enthält, darunter deren Namen, Beschreibungen und Eingabeschemas.

Das Protokoll definiert `ping`nicht mehr. Wenn du die Unterstützung einer Version oder Funktionen prüfen möchtest, rufe `server/discover`.

Großartig, jetzt haben wir alle Funktionen erfasst. Die Frage ist nun: Wann verwenden wir sie? Dieser Client ist ziemlich einfach – einfach in dem Sinne, dass wir die Funktionen ausdrücklich aufrufen müssen, wenn wir sie verwenden möchten. Im nächsten Kapitel erstellen wir einen fortgeschritteneren Client, der Zugriff auf ein eigenes Large Language Model (LLM) hat. Doch zunächst sehen wir uns an, wie wir die Funktionen auf dem Server aufrufen können:

#### Rust

Füge in der `main` Funktion, nachdem du den Client verbunden hast, die Serverinformationen aus und liste einige seiner Funktionen auf. Es gibt keinen `initialize` Handshake; jede Anfrage enthält ihre eigenen Protokollmetadaten.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Funktionen aufrufen

Zum Aufrufen der Funktionen müssen wir sicherstellen, dass wir die richtigen Argumente und in manchen Fällen den Namen der aufzurufenden Funktion angeben.

#### TypeScript

Lies die Begrüßung, rufe den Review-Prompt ab und führe die Addition aus:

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

Im vorherigen Code haben wir:

- eine Ressource namens `greeting` mit `read_resource`.
- aufgerufen und ein Tool namens `add` mit `call_tool`.

#### .NET

1. Fügen wir Code hinzu, um ein Tool aufzurufen:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Um das Ergebnis auszugeben, verwenden wir folgenden Code:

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

Im vorherigen Code haben wir:

- Rechner-Tools mit dem modernen SDK- `client.tool(...).arguments(...).call()` Builder aufgerufen.
- Bei jedem Toolaufruf werden der Toolname und eine `Map` mit den für das jeweilige Tool erforderlichen Argumenten angegeben.
- Die Server-Tools erwarten bestimmte Parameternamen, (zum Beispiel „a“ und „b“ für mathematische Operationen.).
- Die Ergebnisse werden als `CallToolResult` Objekte zurückgegeben, die die Antwort des Servers enthalten.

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

### -5- Client ausführen

Um den Client auszuführen, gib folgenden Befehl im Terminal ein:

#### TypeScript

Führe im Verzeichnis `solution/typescript`Folgendes aus:

```sh
npm ci
npm run build
npm run client
```

Der Client startet das danebenliegende `build/index.js` Serverprojekt; ein separates Server-Terminal ist nicht erforderlich.

#### Python

Führe im Verzeichnis `solution/python`zuerst die
[Einrichtungsanleitung](./solution/python/README.md)aus und starte dann den Client:

```sh
python client.py
```

#### .NET

Erstelle das danebenliegende [Serverprojekt](./solution/server/README.md)und führe anschließend
den Client aus `solution/dotnet`:

```sh
dotnet run
```

#### Java

Stelle zunächst sicher, dass dein MCP-Server unter `http://localhost:8080`läuft. Führe dann den Client aus:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Alternativ kannst du das vollständige Clientprojekt ausführen, das im Lösungsordner bereitgestellt wird. `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Führe im Verzeichnis `solution/rust`die
[Rust-Einrichtungsanleitung](./solution/rust/README.md)aus und starte dann den Client:

```bash
cargo fmt
cargo run
```

## Aufgabe

In dieser Aufgabe wendest du das Gelernte zum Erstellen eines Clients an und erstellst einen eigenen Client.

Hier ist ein Server, den du über deinen Client-Code aufrufen kannst. Versuche, den Server um weitere Funktionen zu ergänzen, damit er interessanter wird.

### TypeScript

Verwende für die Aufgabe diesen aktuellen Server. Füge ein weiteres Tool hinzu und erweitere dann den festgelegten Client, sodass er es aufruft:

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

Beispiele zum Hinzufügen von [Prompts](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) und [Ressourcen](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

findest du in den offiziellen Beispielen. Sieh dir außerdem diesen Link an, der erklärt, wie man [Prompts und Ressourcen aufruft.](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Im [vorherigen Abschnitt](../../../../03-GettingStarted/01-first-server)hast du gelernt, wie man mit Rust einen einfachen MCP-Server erstellt. Du kannst darauf aufbauen oder dir unter diesem Link weitere Beispiele für MCP-Server auf Rust-Basis ansehen: [MCP-Server-Beispiele](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Lösung

Der **Lösungsordner** enthält sprachspezifische Clients. Einige starten einen
lokalen Server, während sich der Java-Client mit einem separat ausgeführten Server verbindet.
Funktionen und Einrichtung unterscheiden sich; befolge die README-Datei für deine Sprache.

### 📁 Lösungsstruktur

Wähle im [Lösungsindex](./solution/README.md)eine Sprache aus. Jede Lösung
hat eigene Projektdateien und eine Einrichtungsanleitung. Das `solution/server` Verzeichnis
enthält einen zusätzlichen .NET-Server.

### 🚀 Was die einzelnen Lösungen enthalten

Jede sprachspezifische Lösung umfasst ein Projekt oder Skript und eine README-Datei
mit Anweisungen zur Einrichtung und Ausführung.

### 📖 Lösungen verwenden

Befolge die README-Datei der ausgewählten Sprache, um Abhängigkeiten zu installieren sowie den Client zu erstellen und auszuführen.
Client. **Beispielausgabe von TypeScript** enthält ein Prompt-Objekt und eine Begrüßung.
Vorlage, den Ressourcentext und ein Tool-Ergebnis. Zum Beispiel:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Die vollständige Dokumentation und Schritt-für-Schritt-Anleitungen finden Sie unter: **[📖 Lösungsdokumentation](./solution/README.md)**

## 🎯 Vollständige Beispiele

Diese eigenständigen Beispiele veranschaulichen verschiedene Client-Operationen. Sie
implementieren nicht alle dieselben Funktionen und verwenden nicht denselben Transport.

### Verfügbare vollständige Beispiele

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java-Client mit Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Vollständiger C# Client mit stdio-Transport und automatischem Serverstart |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript-Client, der Tools, eine Ressource und einen Prompt veranschaulicht |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynchroner Python-Client, der Paginierungscursoren folgt, um alle verfügbaren Tools aufzulisten |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Aktueller Rust-Client, der Tokio für asynchrone Operationen verwendet |

**Was diesen Eintrag ersetzt hat:** Der doppelte Rust-Eintrag wurde entfernt, da er
den veralteten Lebenszyklus und einen nicht vorhandenen benachbarten Serverpfad verwendete. Verwenden Sie die ausführbare
[Rust-Lösung](./solution/rust/README.md), die moderne Discovery nutzt.
Siehe das [Änderungsprotokoll vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
zum entfernten Handshake.

### Erste Schritte mit vollständigen Beispielen

1. **Wählen Sie Ihre bevorzugte Sprache** aus der obigen Tabelle
2. **Überprüfen Sie die vollständige Beispieldatei** um die vollständige Implementierung zu verstehen
3. **Führen Sie das Beispiel aus** mit [`complete_examples.md`](./complete_examples.md)
   oder dem Rust-Lösungsleitfaden
4. **Ändern und erweitern Sie** das Beispiel für Ihren spezifischen Anwendungsfall

Detaillierte Informationen zum Ausführen und Anpassen dieser Beispiele finden Sie unter: **[📖 Dokumentation zu vollständigen Beispielen](./complete_examples.md)**

### 💡 Lösung vs. vollständige Beispiele

| **Lösungsordner** | **Vollständige Beispiele** |
|--------------------|--------------------- |
| Vollständige Projektstruktur mit Build-Dateien | Implementierungen in einer einzigen Datei |
| Sofort mit Abhängigkeiten ausführbar | Fokussierte Codebeispiele |
| Sprachspezifisches Projekt | Lehrreferenz |
| Sprachspezifische Toolchain | Sprachübergreifender Vergleich |

Beide Ansätze sind wertvoll – verwenden Sie den **Lösungsordner** für vollständige Projekte und die **vollständigen Beispiele** zum Lernen und als Referenz.

## Wichtigste Erkenntnisse

Die wichtigsten Erkenntnisse dieses Kapitels zu Clients sind:

- Kann verwendet werden, um Funktionen auf dem Server sowohl zu entdecken als auch aufzurufen.
- Kann einen Server starten, während es selbst gestartet wird (wie in diesem Kapitel) aber Clients können sich auch mit laufenden Servern verbinden.
- Ist eine großartige Möglichkeit, Serverfunktionen neben Alternativen wie dem Inspector auszuprobieren, wie im vorherigen Kapitel beschrieben.

## Überprüfen Sie Ihr Verständnis

Warum Tools auflisten, bevor man eines aufruft? Die Liste zeigt dem Client, welche Tools
verfügbar sind und welche Eingaben jedes Tool erwartet.

## Zusätzliche Ressourcen

- [Clients in MCP erstellen](https://modelcontextprotocol.io/quickstart/client)

## Beispiele

- [Java-Rechner](../samples/java/calculator/README.md)
- [.NET-Rechner](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-Rechner](../samples/javascript/README.md)
- [TypeScript-Rechner](../samples/typescript/README.md)
- [Python-Rechner](../../../../03-GettingStarted/samples/python)
- [Rust-Rechner](../../../../03-GettingStarted/samples/rust)

## Wie geht es weiter?

- Weiter: [Einen Client mit einem LLM erstellen](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->