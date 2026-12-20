# Vytvorenie klienta

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45–90 minút bez času na nastavenie.
**Predpoklad:** [Váš prvý server](../01-first-server/README.md).

**Postup:** [Predchádzajúce: Prvý server](../01-first-server/README.md) |
[Nasledujúce: Klient s LLM](../03-llm-client/README.md).

Klienti sú vlastné aplikácie alebo skripty, ktoré komunikujú priamo so serverom MCP a žiadajú od neho zdroje, nástroje a výzvy. Na rozdiel od používania nástroja inspector, ktorý poskytuje grafické rozhranie na interakciu so serverom, vám napísanie vlastného klienta umožňuje programovú a automatizovanú interakciu. Vývojári tak môžu integrovať možnosti MCP do vlastných pracovných postupov, automatizovať úlohy a vytvárať riešenia prispôsobené konkrétnym potrebám.

## Prehľad

V tejto lekcii sa zoznámite s konceptom klientov v rámci ekosystému (MCP) . Naučíte sa napísať vlastného klienta a pripojiť ho k serveru MCP.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Pochopiť, čo dokáže klient.
- Napísať vlastného klienta.
- Pripojiť klienta k serveru MCP a otestovať ho, aby ste sa uistili, že server funguje podľa očakávaní.

## Čo je potrebné na napísanie klienta?

Ak chcete napísať klienta, budete musieť vykonať tieto kroky:

- **Importovať správne knižnice**. Použijete tú istú knižnicu ako predtým, iba iné konštrukcie.
- **Vytvoriť inštanciu klienta**. To zahŕňa vytvorenie inštancie klienta a jeho pripojenie pomocou zvoleného prenosového mechanizmu.
- **Rozhodnúť sa, ktoré zdroje vypísať**. Váš server MCP obsahuje zdroje, nástroje a výzvy; musíte sa rozhodnúť, ktoré z nich vypíšete.
- **Integrovať klienta do hostiteľskej aplikácie**. Keď poznáte možnosti servera, musíte ich integrovať do hostiteľskej aplikácie, aby sa pri zadaní výzvy alebo iného príkazu používateľom vyvolala príslušná funkcia servera.

Teraz, keď už na vysokej úrovni rozumieme tomu, čo sa chystáme urobiť, pozrime sa na príklad.

### Ktorá požiadavka prichádza ako prvá?

V `2026-07-28` neexistuje `initialize` podanie ruky ani povinné prvé volanie.
Každá požiadavka obsahuje verziu protokolu a možnosti klienta v `_meta`,
preto sú obe nasledujúce požiadavky platné ako prvé:

| Prvá požiadavka | Kedy si ju klient zvolí | Čo vráti server |
| --- | --- | --- |
| `server/discover` | Najprv chce zistiť podporované verzie a možnosti servera. | `supportedVersions`, možnosti a informácie o serveri. |
| `tools/list` (alebo akákoľvek iná bežná požiadavka) | Už pozná požadovanú verziu. | Bežný výsledok alebo `-32022` s podporovanými verziami, ak je verzia nesprávna. |

Servery MUSIA implementovať `server/discover`; klienti ho MÔŽU volať. Niekoľko
nižšie uvedených príkladov najprv vykoná zisťovanie; je to voľba týchto klientov, nie pravidlo
protokolu. Krok `first-request-without-discovery` v
[drôtovom prepisu 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dokazuje, že
aj opačné poradie funguje so skutočným serverom.

Ak si chcete nezáväzne precvičiť prácu s lokálnym kódom a oprávneniami procesov, vyskúšajte
[cvičenie na vyhľadávanie kódu cez Python stdio](./solution/python/code-lookup/README.md).
Používa dočasné úložisko a nevyžaduje model ani cloudový účet.

### Príklad klienta

Pozrime sa na tento príklad klienta:

### TypeScript

Tento kompletný klient sa spúšťa z `solution/typescript` po `npm ci` a `npm run build`:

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

Klient zahrnutý v repozitári vypisuje `for...in` indexy zdrojov, nie ich názvy.
Ak server nevypíše žiadne konkrétne zdroje, nevypíše sa ani žiadny index zdroja; šablóny sa vypisujú samostatne.
Šablóny sa vypisujú samostatne.

## Cvičenie: Napísanie klienta

Ako sme už povedali, teraz si kód podrobne vysvetlíme; pokojne píšte kód spolu s nami, ak chcete.
Vyberte si jeden jazyk. Nasledujúce úryvky na seba nadväzujú; v prípade Pythonu
vložte úryvky s výpisom a volaním do pripojeného `async with`
bloku pred jeho ukončením. V prepojených riešeniach nájdete úplné súbory.

### -1- Importovanie knižníc

Importujte knižnice klienta a prenosu. Pri použití **stdio**, klient spustí
lokálny server a vymieňa si správy cez štandardný vstup a výstup.
Informácie o samostatne hostovanom serveri nájdete v časti
[Streamable HTTP](../06-http-streaming/README.md). Starší prenos HTTP+SSE
je zastaraný; nepoužívajte ho pri nových implementáciách.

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

V jazyku Java vytvoríte klienta, ktorý sa pripojí k serveru MCP z predchádzajúceho cvičenia. Použite rovnakú štruktúru projektu Java Spring Boot ako v časti [Začíname so serverom MCP](../../../../03-GettingStarted/01-first-server/solution/java)a vytvorte novú triedu Java s názvom `SDKClient` v priečinku `src/main/java/com/microsoft/mcp/sample/client/` a pridajte nasledujúce importy:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Do súboru `Cargo.toml` budete musieť pridať nasledujúce závislosti.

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

Potom môžete do kódu klienta importovať potrebné knižnice.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Pokračujme vytvorením inštancie.

### -2- Vytvorenie inštancie klienta a prenosu

Budeme musieť vytvoriť inštanciu prenosu aj klienta:

#### TypeScript

Výslovne zadajte revíziu. `connect()` vykonáva `server/discover`; ak server túto verziu neponúka, operácia zlyhá namiesto toho, aby sa potichu prešlo na staršiu verziu.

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

V tomto príklade `StdioServerParameters` označuje proces servera.
`main` pripojí klienta, odošle požiadavku na zisťovanie, overí odpoveď
a prevezme možnosti deklarované serverom. Vstupný bod sa spúšťa `main`
pomocou `asyncio.run`.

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

V predchádzajúcom kóde sme:

- Importovali potrebné knižnice.
- Vytvorili prenos stdio a klienta `mcpClient`. Klienta použijeme na vypisovanie a vyvolávanie funkcií servera MCP.

Argument odkazuje na skompilovanú DLL servera. Pred spustením tohto klienta zostavte susedný
[projekt servera](./solution/server/README.md) .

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

V predchádzajúcom kóde sme:

- Vytvorili hlavnú metódu, ktorá nastavuje prenos Streamable HTTP smerujúci na `http://localhost:8080`; komunikuje s predvoleným koncovým bodom MCP servera, `/mcp`.
- Vytvorili triedu klienta, ktorá prijíma prenos ako parameter konštruktora.
- Vytvorte synchrónneho klienta z balíka `io.modelcontextprotocol.modern` oficiálnej súpravy SDK a vykonajte zisťovanie `2026-07-28`.
- Použite `HttpClientMcpTransport` na prenos Streamable HTTP pri jednotlivých požiadavkách, bez zastaranej inicializácie alebo protokolových relácií.

#### Rust

Klient Rust zahrnutý v repozitári spúšťa server z `03-GettingStarted/01-first-server/solution/rust`. Na zisťovanie používa `2026-07-28` ako svoju jedinú preferovanú verziu.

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

### -3- Výpis funkcií servera

Teraz máme klienta, ktorý sa dokáže pripojiť, keď sa program spustí. Zatiaľ však nevypisuje svoje funkcie, preto sa tomu budeme venovať teraz:

#### TypeScript

Skontrolujte funkcie, ktoré server deklaruje:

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

Tu vypíšeme dostupné zdroje, `list_resources()` nástroje `list_tools` a vypíšeme ich.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Vyššie je príklad, ako môžeme vypísať nástroje servera. Potom vypíšeme názov každého nástroja.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

V predchádzajúcom kóde sme:

- Zavolali `client.tools().list()` na získanie nástrojov servera.
- Dostali sme objekt `ListToolsResult` obsahujúci informácie o všetkých nástrojoch vrátane ich názvov, opisov a vstupných schém.

Protokol už nedefinuje `ping`. Ak potrebujete skontrolovať podporu verzie alebo možnosti, zavolajte `server/discover`.

Výborne, teraz sme získali všetky funkcie. Kedy ich však použijeme? Tento klient je pomerne jednoduchý v tom zmysle, že funkcie musíme vyvolať výslovne, keď ich chceme použiť. V nasledujúcej kapitole vytvoríme pokročilejšieho klienta, ktorý bude mať prístup k vlastnému veľkému jazykovému modelu (LLM). Zatiaľ sa však pozrime na to, ako môžeme vyvolávať funkcie servera:

#### Rust

Vo funkcii `main` po pripojení klienta načítajte informácie o serveri a vypíšte niektoré jeho funkcie. Neexistuje žiadne `initialize` podanie ruky; každá požiadavka obsahuje vlastné metadáta protokolu.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Vyvolanie funkcií

Ak chceme funkcie vyvolať, musíme zadať správne argumenty a v niektorých prípadoch aj názov funkcie, ktorú sa pokúšame vyvolať.

#### TypeScript

Načítajte pozdrav, získajte výzvu na kontrolu a zavolajte sčítanie:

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

V predchádzajúcom kóde sme:

- Zavolali zdroj s názvom `greeting` pomocou `read_resource`.
- Vyvolali nástroj s názvom `add` pomocou `call_tool`.

#### .NET

1. Pridajme kód na zavolanie nástroja:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Tu je kód na spracovanie a vypísanie výsledku:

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

V predchádzajúcom kóde sme:

- Volali nástroje kalkulačky pomocou moderného nástroja SDK `client.tool(...).arguments(...).call()` builder.
- Každé volanie nástroja určuje názov nástroja a `Map` argumentov požadovaných týmto nástrojom.
- Nástroje servera očakávajú konkrétne názvy parametrov, (napríklad „a“, „b“ pri matematických operáciách).
- Výsledky sa vracajú ako objekty `CallToolResult` obsahujúce odpoveď servera.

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

### -5- Spustenie klienta

Ak chcete klienta spustiť, zadajte v termináli nasledujúci príkaz:

#### TypeScript

V adresári `solution/typescript`spustite:

```sh
npm ci
npm run build
npm run client
```

Klient spustí svoj susedný `build/index.js` server; samostatný terminál servera nie je potrebný.

#### Python

V adresári `solution/python`postupujte podľa jeho
[pokynov na nastavenie](./solution/python/README.md)a potom spustite:

```sh
python client.py
```

#### .NET

Zostavte susedný [projekt servera](./solution/server/README.md)a potom spustite
klienta z adresára `solution/dotnet`:

```sh
dotnet run
```

#### Java

Najprv sa uistite, že server MCP beží na adrese `http://localhost:8080`. Potom spustite klienta:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Prípadne môžete spustiť celý projekt klienta, ktorý sa nachádza v priečinku s riešením `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

V adresári `solution/rust`postupujte podľa
[príručky nastavenia pre Rust](./solution/rust/README.md)a potom spustite:

```bash
cargo fmt
cargo run
```

## Zadanie

V tomto zadaní využijete poznatky z tvorby klienta a vytvoríte vlastného klienta.

Tu je server, ktorý môžete použiť a volať z kódu klienta. Skúste do servera pridať ďalšie funkcie, aby bol zaujímavejší.

### TypeScript

V zadaní použite tento aktuálny server. Pridajte ďalší nástroj a potom rozšírte klienta s pevne určenou verziou tak, aby ho volal:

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

Pozrite si oficiálne príklady, ako pridať [výzvy](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) a [zdroje](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Pozrite si tiež tento odkaz, kde nájdete informácie o vyvolávaní [výziev a zdrojov](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

V [predchádzajúcej časti](../../../../03-GettingStarted/01-first-server)ste sa naučili vytvoriť jednoduchý server MCP v jazyku Rust. Môžete pokračovať v jeho rozširovaní alebo si pozrieť ďalšie príklady serverov MCP založených na Ruste: [Príklady serverov MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Riešenie

Priečinok **s riešením** obsahuje klientov pre jednotlivé jazyky. Niektorí spúšťajú
lokálny server, zatiaľ čo klient Java sa pripája k samostatne spustenému serveru.
Možnosti a nastavenie sa líšia; postupujte podľa súboru README pre svoj jazyk.

### 📁 Štruktúra riešenia

Vyberte si jazyk v [indexe riešení](./solution/README.md). Každé riešenie
má vlastné projektové súbory a príručku nastavenia. Adresár `solution/server` obsahuje ďalší server .NET.
obsahuje ďalší server .NET.

### 🚀 Čo obsahuje každé riešenie

Každé riešenie pre konkrétny jazyk obsahuje projekt alebo skript a súbor README
s pokynmi na nastavenie a spustenie.

### 📖 Používanie riešení

Pri inštalácii závislostí, zostavení a spustení klienta postupujte podľa súboru README pre vybraný jazyk.
klienta. **Ukážkový výstup TypeScriptu** obsahuje objekt výzvy a pozdrav
šablónu, text zdroja a výsledok nástroja. Napríklad:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Úplnú dokumentáciu a podrobné pokyny nájdete na stránke: **[📖 Dokumentácia k riešeniu](./solution/README.md)**

## 🎯 Kompletné príklady

Tieto samostatné príklady ilustrujú rôzne operácie klienta. Neimplementujú
všetky rovnaké funkcie ani nepoužívajú rovnaký prenos.

### Dostupné kompletné príklady

| Jazyk | Súbor | Opis |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Klient Java používajúci Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Kompletný klient C# používajúci prenos stdio s automatickým spustením servera |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Klient TypeScript demonštrujúci nástroje, zdroj a prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynchrónny klient Python, ktorý sleduje kurzory stránkovania a vypíše všetky dostupné nástroje |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Aktuálny klient Rust používajúci Tokio na asynchrónne operácie |

**Čo ho nahradilo:** Duplicitný záznam pre Rust bol odstránený, pretože používal
zastaraný životný cyklus a neexistujúcu cestu k sprievodnému serveru. Použite spustiteľné
[riešenie v Rust](./solution/rust/README.md), ktoré využíva moderné zisťovanie.
Pozrite si [záznam zmien z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
o odstránenom podaní ruky.

### Začíname s kompletnými príkladmi

1. **Vyberte si preferovaný jazyk** z tabuľky vyššie
2. **Prezrite si súbor s kompletným príkladom** a oboznámte sa s celou implementáciou
3. **Spustite príklad** pomocou [`complete_examples.md`](./complete_examples.md)
   alebo postupujte podľa príručky k riešeniu v Rust
4. **Upravte a rozšírte** príklad pre svoj konkrétny prípad použitia

Podrobnú dokumentáciu o spúšťaní a prispôsobovaní týchto príkladov nájdete na stránke: **[📖 Dokumentácia ku kompletným príkladom](./complete_examples.md)**

### 💡 Riešenie verzus kompletné príklady

| **Priečinok s riešením** | **Kompletné príklady** |
|--------------------|--------------------- |
| Úplná štruktúra projektu so súbormi na zostavenie | Implementácie v jednom súbore |
| Pripravené na spustenie vrátane závislostí | Zamerané ukážky kódu |
| Projekt špecifický pre daný jazyk | Vzdelávacia pomôcka |
| Nástroje špecifické pre daný jazyk | Porovnanie naprieč jazykmi |

Oba prístupy sú užitočné – použite **priečinok s riešením** pre kompletné projekty a **kompletné príklady** na učenie a ako referenciu.

## Kľúčové poznatky

Z tejto kapitoly o klientoch vyplývajú tieto kľúčové poznatky:

- Možno ich použiť na zisťovanie aj vyvolávanie funkcií na serveri.
- Môžu spustiť server súčasne so svojím spustením (ako v tejto kapitole) ale klienti sa môžu pripojiť aj k už spusteným serverom.
- Sú skvelým spôsobom, ako otestovať možnosti servera a porovnať ich s alternatívami, ako je Inspector, opísaný v predchádzajúcej kapitole.

## Overte si, čo ste sa naučili

Prečo pred zavolaním nástroja vypísať dostupné nástroje? Zoznam klientovi ukazuje, ktoré nástroje sú
dostupné a aký vstup každý z nich očakáva.

## Ďalšie zdroje

- [Vytváranie klientov v MCP](https://modelcontextprotocol.io/quickstart/client)

## Ukážky

- [Kalkulačka v Java](../samples/java/calculator/README.md)
- [Kalkulačka v .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka v JavaScripte](../samples/javascript/README.md)
- [Kalkulačka v TypeScripte](../samples/typescript/README.md)
- [Kalkulačka v Pythone](../../../../03-GettingStarted/samples/python)
- [Kalkulačka v Rust](../../../../03-GettingStarted/samples/rust)

## Čo nasleduje

- Ďalej: [Vytvorenie klienta s LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->