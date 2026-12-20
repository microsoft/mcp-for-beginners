# Creare un client

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante. **Stima della durata:** 45–90 minuti, esclusa la configurazione.
**Prerequisito:** [Il tuo primo server](../01-first-server/README.md).

**Percorso:** [Precedente: Primo server](../01-first-server/README.md) |
[Successivo: Client con un LLM](../03-llm-client/README.md).

I client sono applicazioni o script personalizzati che comunicano direttamente con un server MCP per richiedere risorse, strumenti e prompt. A differenza dell'uso dello strumento Inspector, che fornisce un'interfaccia grafica per interagire con il server, scrivere un client personalizzato consente interazioni programmatiche e automatizzate. Questo permette agli sviluppatori di integrare le funzionalità MCP nei propri flussi di lavoro, automatizzare le attività e creare soluzioni personalizzate in base a esigenze specifiche.

## Panoramica

Questa lezione introduce il concetto di client nell'ecosistema del Model Context Protocol (MCP) . Imparerai a scrivere un client personalizzato e a connetterlo a un server MCP.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Capire cosa può fare un client.
- Scrivere un client personalizzato.
- Connettere e testare il client con un server MCP per verificare che quest'ultimo funzioni come previsto.

## Cosa serve per scrivere un client?

Per scrivere un client, dovrai:

- **Importare le librerie corrette**. Userai la stessa libreria di prima, ma costrutti diversi.
- **Istanziare un client**. Dovrai creare un'istanza del client e connetterla al metodo di trasporto scelto.
- **Decidere quali risorse elencare**. Il tuo server MCP include risorse, strumenti e prompt: dovrai decidere quali elencare.
- **Integrare il client in un'applicazione host**. Una volta note le funzionalità del server, dovrai integrarlo nella tua applicazione host, in modo che quando un utente inserisce un prompt o un altro comando venga richiamata la funzionalità corrispondente del server.

Ora che abbiamo compreso a grandi linee cosa faremo, passiamo a un esempio.

### Quale richiesta viene prima?

In `2026-07-28` non c'è alcun `initialize` handshake né alcuna chiamata iniziale obbligatoria.
Ogni richiesta include la versione del protocollo e le funzionalità del client in `_meta`,
quindi entrambe le seguenti richieste possono essere inviate per prime:

| Prima richiesta | Quando un client la sceglie | Cosa restituisce il server |
| --- | --- | --- |
| `server/discover` | Vuole conoscere le versioni supportate e le funzionalità del server prima di fare qualsiasi altra cosa. | `supportedVersions`, le funzionalità e le informazioni sul server. |
| `tools/list` (o qualsiasi altra richiesta ordinaria) | Conosce già la versione che vuole usare. | Il risultato ordinario oppure `-32022` con le versioni supportate se la versione non è valida. |

I server DEVONO implementare `server/discover`; i client POSSONO chiamarlo. Diversi
esempi seguenti eseguono prima la fase di discovery: è una scelta di quei client, non una
regola del protocollo. Il passaggio `first-request-without-discovery` nel
[tracciato wire 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dimostra che
anche l'altro ordine funziona con un server reale.

Per esercitarti facoltativamente con codice locale e autorizzazioni dei processi, prova l'
[esercizio di ricerca del codice tramite stdio in Python](./solution/python/code-lookup/README.md).
Usa un repository temporaneo e non richiede un modello né un account cloud.

### Un client di esempio

Diamo un'occhiata a questo client di esempio:

### TypeScript

Questo client completo viene eseguito da `solution/typescript` dopo `npm ci` e `npm run build`:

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

Il ciclo del client incluso nel repository `for...in` stampa gli indici delle risorse, non i nomi delle risorse. Non stampa indici se il server non elenca risorse concrete; i template vengono elencati separatamente.
Non stampa indici se il server non elenca risorse concrete; i template vengono elencati separatamente.
le risorse; i template vengono elencati separatamente.

## Esercizio: scrivere un client

Come detto sopra, spieghiamo il codice con calma; sentiti libero di seguirlo scrivendo il codice anche tu.
Scegli un linguaggio. I frammenti seguenti si basano l'uno sull'altro; per Python,
inserisci i frammenti di elenco e invocazione nel `async with`
blocco connesso, prima che termini. Le soluzioni collegate includono file completi.

### -1- Importare le librerie

Importa le librerie del client e del trasporto. Con **stdio**, un client avvia un
server locale e scambia messaggi tramite il suo input e output standard.
Per un server ospitato separatamente, consulta
[Streamable HTTP](../06-http-streaming/README.md). Il trasporto HTTP+SSE precedente
è deprecato; non usarlo nelle nuove implementazioni.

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

Per Java, creerai un client che si connette al server MCP dell'esercizio precedente. Usando la stessa struttura di progetto Java Spring Boot introdotta in [Introduzione al server MCP](../../../../03-GettingStarted/01-first-server/solution/java), crea una nuova classe Java chiamata `SDKClient` nella cartella `src/main/java/com/microsoft/mcp/sample/client/` e aggiungi le seguenti importazioni:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Dovrai aggiungere le seguenti dipendenze al tuo file `Cargo.toml` .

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

Da lì, potrai importare le librerie necessarie nel codice del client.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Passiamo all'istanziazione.

### -2- Istanziare il client e il trasporto

Dovremo creare un'istanza del trasporto e una del client:

#### TypeScript

Specifica esplicitamente la revisione. `connect()` esegue `server/discover`; se un server non offre questa versione, l'operazione fallisce invece di passare silenziosamente a una versione precedente.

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

In questo esempio, `StdioServerParameters` identifica il processo del server.
`main` connette il client, invia una richiesta di discovery, convalida la risposta
e adotta le funzionalità dichiarate dal server. Il punto di ingresso viene eseguito `main`
con `asyncio.run`.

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

Nel codice precedente abbiamo:

- Importato le librerie necessarie.
- Creato un trasporto stdio e un client `mcpClient`. Useremo quest'ultimo per elencare e invocare le funzionalità del server MCP.

L'argomento indica una DLL compilata del server. Compila il progetto
[del server](./solution/server/README.md) adiacente prima di eseguire questo client.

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

Nel codice precedente abbiamo:

- Creato un metodo main che configura un trasporto Streamable HTTP diretto a `http://localhost:8080`; comunica con l'endpoint MCP predefinito del server, `/mcp`.
- Creato una classe client che accetta il trasporto come parametro del costruttore.
- Crea un client sincrono dal pacchetto `io.modelcontextprotocol.modern` dell'SDK ufficiale ed esegui la discovery `2026-07-28`.
- Usa `HttpClientMcpTransport` per Streamable HTTP per richiesta, senza inizializzazione legacy né sessioni di protocollo.

#### Rust

Il client Rust incluso nel repository avvia il server da `03-GettingStarted/01-first-server/solution/rust`. Esegue la discovery usando `2026-07-28` come unica versione preferita.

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

### -3- Elencare le funzionalità del server

Ora abbiamo un client che può connettersi quando il programma viene eseguito. Tuttavia, non elenca ancora le funzionalità: vediamo come farlo.

#### TypeScript

Esamina le funzionalità dichiarate dal server:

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

Qui elenchiamo le risorse disponibili, `list_resources()` e gli strumenti, `list_tools` e li stampiamo.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Ecco un esempio di come elencare gli strumenti del server. Poi stampiamo il nome di ciascuno strumento.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Nel codice precedente abbiamo:

- Chiamato `client.tools().list()` per ottenere gli strumenti del server.
- Ricevuto un `ListToolsResult` che contiene informazioni su tutti gli strumenti, inclusi nomi, descrizioni e schemi di input.

Il protocollo non definisce più `ping`. Quando devi verificare il supporto delle versioni o le funzionalità, chiama `server/discover`.

Ottimo, ora abbiamo acquisito tutte le funzionalità. Ma quando le usiamo? Questo client è piuttosto semplice, nel senso che dovremo invocare esplicitamente le funzionalità quando ci serviranno. Nel prossimo capitolo creeremo un client più avanzato, che potrà accedere a un proprio modello linguistico di grandi dimensioni, o LLM. Per ora, vediamo come invocare le funzionalità del server:

#### Rust

Nella funzione `main` , dopo aver connesso il client, leggi le informazioni sul server ed elenca alcune delle sue funzionalità. Non c'è alcun `initialize` handshake; ogni richiesta include i propri metadati del protocollo.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Invocare le funzionalità

Per invocare le funzionalità, dobbiamo assicurarci di specificare gli argomenti corretti e, in alcuni casi, il nome dell'elemento che vogliamo invocare.

#### TypeScript

Leggi il messaggio di saluto, recupera il prompt di revisione e richiama l'addizione:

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

Nel codice precedente abbiamo:

- Chiamato una risorsa denominata `greeting` usando `read_resource`.
- Invocato uno strumento denominato `add` usando `call_tool`.

#### .NET

1. Aggiungiamo del codice per chiamare uno strumento:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Per stampare il risultato, ecco del codice per gestirlo:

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

Nel codice precedente abbiamo:

- Chiamato gli strumenti della calcolatrice usando il moderno `client.tool(...).arguments(...).call()` builder dell'SDK.
- Ogni chiamata a uno strumento specifica il nome dello strumento e una `Map` serie di argomenti richiesti da quello strumento.
- Gli strumenti del server si aspettano nomi di parametri specifici (come "a" e "b" per le operazioni matematiche).
- I risultati vengono restituiti come oggetti `CallToolResult` contenenti la risposta del server.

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

### -5- Eseguire il client

Per eseguire il client, digita il seguente comando nel terminale:

#### TypeScript

Da `solution/typescript`, esegui:

```sh
npm ci
npm run build
npm run client
```

Il client avvia il `build/index.js` server adiacente; non serve un terminale separato per il server.

#### Python

Da `solution/python`, segui le
[istruzioni di configurazione](./solution/python/README.md)e poi esegui:

```sh
python client.py
```

#### .NET

Compila il progetto [del server](./solution/server/README.md)adiacente, quindi esegui
il client da `solution/dotnet`:

```sh
dotnet run
```

#### Java

Per prima cosa, assicurati che il server MCP sia in esecuzione su `http://localhost:8080`. Quindi esegui il client:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

In alternativa, puoi eseguire il progetto client completo fornito nella cartella della soluzione `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Da `solution/rust`, segui la
[guida alla configurazione di Rust](./solution/rust/README.md)e poi esegui:

```bash
cargo fmt
cargo run
```

## Compito

In questo compito, userai ciò che hai imparato per creare un client, realizzandone uno personalizzato.

Ecco un server che puoi usare e chiamare tramite il codice del client. Prova ad aggiungere altre funzionalità al server per renderlo più interessante.

### TypeScript

Per il compito, usa questo server esistente. Aggiungi un altro strumento, poi estendi il client con revisione bloccata affinché lo richiami:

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

Consulta gli esempi ufficiali per aggiungere [prompt](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) e [risorse](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Inoltre, consulta questo collegamento per scoprire come invocare [prompt e risorse](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Nella [sezione precedente](../../../../03-GettingStarted/01-first-server), hai imparato a creare un semplice server MCP con Rust. Puoi continuare a svilupparlo oppure consultare questo collegamento per altri esempi di server MCP basati su Rust: [Esempi di server MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Soluzione

La **cartella della soluzione** contiene client specifici per ciascun linguaggio. Alcuni avviano un
server locale, mentre il client Java si connette a un server in esecuzione separatamente.
Le funzionalità e la configurazione variano; segui il README del tuo linguaggio.

### 📁 Struttura della soluzione

Scegli un linguaggio nell' [indice delle soluzioni](./solution/README.md). Ogni soluzione
include i propri file di progetto e la guida alla configurazione. La `solution/server` directory
contiene un server .NET aggiuntivo.

### 🚀 Contenuto di ciascuna soluzione

Ogni soluzione specifica per un linguaggio include un progetto o uno script e un README
con le istruzioni di configurazione e di esecuzione.

### 📖 Uso delle soluzioni

Segui il README del linguaggio selezionato per installare le dipendenze, compilare ed eseguire
il client. **L'output di esempio TypeScript** include un oggetto prompt e un messaggio di saluto
modello, il testo della risorsa e il risultato di uno strumento. Ad esempio:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Per la documentazione completa e le istruzioni dettagliate, consulta: **[📖 Documentazione della soluzione](./solution/README.md)**

## 🎯 Esempi completi

Questi esempi autonomi illustrano diverse operazioni client. Non
implementano tutti le stesse funzionalità né usano lo stesso trasporto.

### Esempi completi disponibili

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Client Java che usa HTTP streamable |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Client C completo# che usa il trasporto stdio con avvio automatico del server |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Client TypeScript che illustra strumenti, una risorsa e un prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Client Python asincrono che segue i cursori di paginazione per elencare tutti gli strumenti disponibili |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Client Rust aggiornato che usa Tokio per le operazioni asincrone |

**Cosa lo ha sostituito:** La voce Rust duplicata è stata rimossa perché usava
il ciclo di vita precedente e un percorso inesistente per il server fratello. Usa la
[soluzione Rust](./solution/rust/README.md), che seleziona il rilevamento moderno.
Consulta il [changelog del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
per l'handshake rimosso.

### Introduzione agli esempi completi

1. **Scegli il linguaggio che preferisci** dalla tabella qui sopra
2. **Esamina il file di esempio completo** per comprendere l'implementazione completa
3. **Esegui l'esempio** usando [`complete_examples.md`](./complete_examples.md)
   oppure la guida alla soluzione Rust
4. **Modifica ed estendi** l'esempio per il tuo caso d'uso specifico

Per informazioni dettagliate sull'esecuzione e la personalizzazione di questi esempi, consulta: **[📖 Documentazione degli esempi completi](./complete_examples.md)**

### 💡 Soluzione o esempi completi

| **Cartella della soluzione** | **Esempi completi** |
|--------------------|--------------------- |
| Struttura completa del progetto con file di build | Implementazioni in un singolo file |
| Pronti per essere eseguiti con le dipendenze | Esempi di codice mirati |
| Progetto specifico per il linguaggio | Riferimento didattico |
| Strumenti specifici per il linguaggio | Confronto tra linguaggi |

Entrambi gli approcci sono utili: usa la **cartella della soluzione** per i progetti completi e gli **esempi completi** per l'apprendimento e come riferimento.

## Concetti chiave

Ecco i concetti chiave di questo capitolo sui client:

- Possono essere usati sia per individuare sia per richiamare funzionalità sul server.
- Possono avviare un server mentre si avviano ((come in questo capitolo)) ma i client possono anche connettersi a server già in esecuzione.
- Sono un ottimo modo per provare le funzionalità del server, oltre ad alternative come Inspector, descritto nel capitolo precedente.

## Verifica la tua comprensione

Perché elencare gli strumenti prima di richiamarne uno? L'elenco indica al client quali strumenti sono
disponibili e quale input si aspetta ciascuno di essi.

## Risorse aggiuntive

- [Creazione di client in MCP](https://modelcontextprotocol.io/quickstart/client)

## Esempi

- [Calcolatrice Java](../samples/java/calculator/README.md)
- [Calcolatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calcolatrice JavaScript](../samples/javascript/README.md)
- [Calcolatrice TypeScript](../samples/typescript/README.md)
- [Calcolatrice Python](../../../../03-GettingStarted/samples/python)
- [Calcolatrice Rust](../../../../03-GettingStarted/samples/rust)

## E adesso?

- Avanti: [Creazione di un client con un LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->