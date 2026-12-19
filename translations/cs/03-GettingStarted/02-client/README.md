# Vytvoření klienta

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník. **Odhadovaná doba:** 45–90 minut bez času na nastavení.
**Předpoklady:** [Váš první server](../01-first-server/README.md).

**Průvodce:** [Předchozí: První server](../01-first-server/README.md) |
[Další: Klient s LLM](../03-llm-client/README.md).

Klienti jsou vlastní aplikace nebo skripty, které komunikují přímo se serverem MCP a vyžadují od něj prostředky, nástroje a výzvy. Na rozdíl od použití nástroje inspector, který poskytuje grafické rozhraní pro interakci se serverem, vám napsání vlastního klienta umožňuje programovou a automatizovanou interakci. Vývojáři tak mohou integrovat možnosti MCP do vlastních pracovních postupů, automatizovat úlohy a vytvářet vlastní řešení přizpůsobená konkrétním potřebám.

## Přehled

V této lekci se seznámíte s konceptem klientů v ekosystému Model Context Protocol (MCP) . Naučíte se napsat vlastního klienta a připojit ho k serveru MCP.

## Cíle výuky

Na konci této lekce budete umět:

- Pochopit, co klient dokáže.
- Napsat vlastního klienta.
- Připojit klienta k serveru MCP a otestovat ho, abyste ověřili, že server funguje podle očekávání.

## Co obnáší napsání klienta?

Při psaní klienta budete muset provést následující:

- **Importovat správné knihovny**. Použijete stejnou knihovnu jako předtím, jen jiné konstrukce.
- **Vytvořit instanci klienta**. To zahrnuje vytvoření instance klienta a jeho připojení pomocí zvoleného transportního mechanismu.
- **Rozhodnout, které prostředky vypsat**. Server MCP poskytuje prostředky, nástroje a výzvy; musíte se rozhodnout, které z nich vypsat.
- **Integrovat klienta do hostitelské aplikace**. Jakmile znáte možnosti serveru, musíte ho integrovat do hostitelské aplikace, aby se při zadání výzvy nebo jiného příkazu uživatelem vyvolala odpovídající funkce serveru.

Teď, když máme rámcovou představu o tom, co budeme dělat, podívejme se na příklad.

### Který požadavek přijde jako první?

V `2026-07-28` není žádné `initialize` navázání spojení ani povinné první volání.
Každý požadavek obsahuje svou verzi protokolu a schopnosti klienta v `_meta`,
takže oba následující požadavky mohou být první:

| První požadavek | Kdy si ho klient zvolí | Co server vrátí |
| --- | --- | --- |
| `server/discover` | Než udělá cokoli dalšího, chce znát podporované verze a schopnosti serveru. | `supportedVersions`, schopnosti a informace o serveru. |
| `tools/list` (nebo jakýkoli jiný běžný požadavek) | Už ví, kterou verzi chce použít. | Běžný výsledek, případně `-32022` s podporovanými verzemi, pokud je verze nesprávná. |

Servery MUSÍ implementovat `server/discover`; klienti ji MOHOU volat. Několik níže uvedených
příkladů nejprve provádí zjišťování; je to volba daných klientů, nikoli
pravidlo protokolu. Krok `first-request-without-discovery` v
[drátovém přepisu 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dokazuje, že
funguje i druhé pořadí při komunikaci se skutečným serverem.

Chcete-li si volitelně procvičit práci s místním kódem a oprávněními procesů, vyzkoušejte
[cvičení s vyhledáváním kódu přes Python stdio](./solution/python/code-lookup/README.md).
Používá jednorázový repozitář a nevyžaduje model ani cloudový účet.

### Ukázkový klient

Podívejme se na tohoto ukázkového klienta:

### TypeScript

Tento kompletní klient se spouští z `solution/typescript` po `npm ci` a `npm run build`:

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

Klient, jehož zdrojový kód je součástí projektu, ve své `for...in` smyčce vypisuje indexy prostředků, nikoli jejich názvy. Pokud server neuvádí žádné konkrétní
prostředky, nevypíše žádné indexy; šablony se vypisují samostatně.
Šablony se vypisují samostatně.

## Cvičení: Napsání klienta

Jak už jsme uvedli, kód si vysvětlíme podrobně; klidně si ho při tom pište spolu s námi.
Vyberte si jeden jazyk. Následující ukázky na sebe navazují; v případě Pythonu
vložte ukázky výpisu a volání do připojeného bloku `async with`
před jeho ukončením. Propojená řešení obsahují kompletní soubory.

### -1- Import knihoven

Importujte knihovny klienta a transportní vrstvy. Při použití **stdio**, klient spustí
místní server a vyměňuje si s ním zprávy prostřednictvím standardního vstupu a výstupu.
Informace o samostatně hostovaném serveru najdete v části
[Streamable HTTP](../06-http-streaming/README.md). Starší transport HTTP+SSE
je zastaralý; nepoužívejte ho v nových implementacích.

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

V Javě vytvoříte klienta, který se připojí k serveru MCP z předchozího cvičení. Použijte stejnou strukturu projektu Java Spring Boot jako v části [Začínáme se serverem MCP](../../../../03-GettingStarted/01-first-server/solution/java)a vytvořte novou třídu Java s názvem `SDKClient` ve složce `src/main/java/com/microsoft/mcp/sample/client/` a přidejte následující importy:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Do souboru `Cargo.toml` bude potřeba přidat následující závislosti.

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

Poté můžete do kódu klienta importovat potřebné knihovny.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Přejděme k vytvoření instancí.

### -2- Vytvoření instance klienta a transportu

Musíme vytvořit instanci transportu i klienta:

#### TypeScript

Výslovně připněte konkrétní revizi. `connect()` provádí `server/discover`; pokud server tuto verzi nenabízí, dojde k chybě, místo aby se bez upozornění přešlo na nižší verzi.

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

V tomto příkladu `StdioServerParameters` identifikuje proces serveru.
`main` připojí klienta, odešle požadavek na zjištění schopností, ověří odpověď
a převezme schopnosti deklarované serverem. Vstupní bod se spouští `main`
pomocí `asyncio.run`.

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

V předchozím kódu jsme:

- Importovali potřebné knihovny.
- Vytvořili transport stdio a klienta `mcpClient`. Klienta použijeme k výpisu a vyvolávání funkcí serveru MCP.

Argument ukazuje na zkompilovaný soubor DLL serveru. Před spuštěním tohoto klienta sestavte sousední projekt
[serveru](./solution/server/README.md) .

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

V předchozím kódu jsme:

- Vytvořili hlavní metodu, která nastavuje transport Streamable HTTP směřující na adresu `http://localhost:8080`; komunikuje s výchozím koncovým bodem MCP serveru, `/mcp`.
- Vytvořili třídu klienta, která přebírá transport jako parametr konstruktoru.
- Vytvořte synchronního klienta z balíčku `io.modelcontextprotocol.modern` oficiálního SDK a zjistěte `2026-07-28`.
- Použijte `HttpClientMcpTransport` pro Streamable HTTP na úrovni jednotlivých požadavků, bez starší inicializace nebo relací protokolu.

#### Rust

Klient v repozitáři spouští server z `03-GettingStarted/01-first-server/solution/rust`. Zjišťování používá s `2026-07-28` jako jedinou preferovanou verzí.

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

### -3- Výpis funkcí serveru

Nyní máme klienta, který se dokáže připojit, pokud se program spustí. Zatím ale jeho funkce nevypisuje, takže se na to teď podíváme:

#### TypeScript

Prohlédněte si funkce deklarované serverem:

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

Zde vypíšeme dostupné prostředky, `list_resources()` a nástroje, `list_tools` a zobrazíme je.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Výše je ukázka výpisu nástrojů serveru. Poté vypíšeme název každého nástroje.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

V předchozím kódu jsme:

- Zavolali `client.tools().list()` a získali nástroje serveru.
- Obdrželi jsme objekt `ListToolsResult` , který obsahuje informace o všech nástrojích, včetně jejich názvů, popisů a vstupních schémat.

Protokol již nedefinuje `ping`. Pokud potřebujete ověřit podporu verzí nebo schopností, zavolejte `server/discover`.

Skvělé, nyní jsme zachytili všechny funkce. Kdy je ale použijeme? Tento klient je poměrně jednoduchý v tom smyslu, že příslušné funkce musíme výslovně volat, když je chceme použít. V další kapitole vytvoříme pokročilejšího klienta, který bude mít přístup k vlastnímu velkému jazykovému modelu (LLM). Prozatím se podívejme, jak můžeme funkce serveru vyvolávat:

#### Rust

Ve funkci `main` po připojení klienta načtěte informace o serveru a vypište některé jeho funkce. Žádné `initialize` navázání spojení se neprovádí; každý požadavek obsahuje vlastní metadata protokolu.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Vyvolání funkcí

Chceme-li funkce vyvolat, musíme zadat správné argumenty a v některých případech také název funkce, kterou chceme vyvolat.

#### TypeScript

Načtěte pozdrav, získejte výzvu k revizi a zavolejte sčítání:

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

V předchozím kódu jsme:

- Zavolali prostředek s názvem `greeting` pomocí `read_resource`.
- Vyvolali nástroj s názvem `add` pomocí `call_tool`.

#### .NET

1. Přidejme kód pro zavolání nástroje:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. K vypsání výsledku použijte následující kód:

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

V předchozím kódu jsme:

- Zavolali kalkulační nástroje pomocí moderního SDK a jeho `client.tool(...).arguments(...).call()` builderu.
- Každé volání nástroje určuje název nástroje a `Map` argumentů požadovaných daným nástrojem.
- Nástroje serveru očekávají konkrétní názvy parametrů, (například „a“ a „b“ pro matematické operace).
- Výsledky se vracejí jako objekty `CallToolResult` obsahující odpověď serveru.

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

### -5- Spuštění klienta

Klienta spustíte zadáním následujícího příkazu v terminálu:

#### TypeScript

Ve složce `solution/typescript`spusťte:

```sh
npm ci
npm run build
npm run client
```

Klient spustí sousední `build/index.js` server; samostatné okno terminálu pro server není potřeba.

#### Python

Ve složce `solution/python`postupujte podle
[pokynů k nastavení](./solution/python/README.md)a potom spusťte:

```sh
python client.py
```

#### .NET

Sestavte sousední projekt [serveru](./solution/server/README.md)a poté spusťte
klienta ze složky `solution/dotnet`:

```sh
dotnet run
```

#### Java

Nejprve ověřte, že server MCP běží na adrese `http://localhost:8080`. Pak spusťte klienta:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Případně můžete spustit celý projekt klienta, který je k dispozici ve složce řešení `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Ve složce `solution/rust`postupujte podle
[příručky k nastavení Rustu](./solution/rust/README.md)a potom spusťte:

```bash
cargo fmt
cargo run
```

## Zadání

V tomto zadání využijete své znalosti tvorby klientů a vytvoříte vlastního klienta.

Zde je server, který můžete volat z kódu klienta. Zkuste do něj přidat další funkce, aby byl zajímavější.

### TypeScript

Pro zadání použijte tento aktuální server. Přidejte další nástroj a poté upravte klienta s připnutou verzí tak, aby ho volal:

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

Pokyny k přidávání [výzev](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) a [prostředků](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Podívejte se také na tento odkaz, kde se dozvíte, jak vyvolávat [výzvy a prostředky](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

V [předchozí části](../../../../03-GettingStarted/01-first-server)jste se naučili vytvořit jednoduchý server MCP v Rustu. Můžete na něm dále stavět nebo se podívat na tento odkaz, kde najdete další příklady serverů MCP založených na Rustu: [Příklady serverů MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Řešení

Složka **řešení** obsahuje klienty pro jednotlivé jazyky. Někteří spouštějí
místní server, zatímco klient Java se připojuje k samostatně spuštěnému serveru.
Možnosti a nastavení se liší; postupujte podle souboru README pro svůj jazyk.

### 📁 Struktura řešení

Jazyk vyberte v [rejstříku řešení](./solution/README.md). Každé řešení má
vlastní soubory projektu a průvodce nastavením. Adresář `solution/server` obsahuje další server .NET.
obsahuje další server .NET.

### 🚀 Co jednotlivá řešení obsahují

Každé řešení pro konkrétní jazyk obsahuje projekt nebo skript a soubor README
s pokyny k nastavení a spuštění.

### 📖 Použití řešení

Při instalaci závislostí, sestavení a spuštění klienta postupujte podle souboru README
pro vybraný jazyk. **Ukázkový výstup TypeScriptu** obsahuje objekt výzvy a pozdrav.
šablonu, text prostředku a výsledek nástroje. Například:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Úplnou dokumentaci a pokyny krok za krokem najdete zde: **[📖 Dokumentace k řešení](./solution/README.md)**

## 🎯 Úplné příklady

Tyto samostatné příklady ukazují různé operace klienta. Neimplementují
všechny stejné funkce ani nepoužívají stejný přenosový protokol.

### Dostupné úplné příklady

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Klient Java používající Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Úplný klient v jazyce C# používající přenos přes stdio s automatickým spuštěním serveru |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Klient TypeScript předvádějící nástroje, prostředek a prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynchronní klient Python, který pomocí kurzorů stránkování vypíše všechny dostupné nástroje |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Aktuální klient Rust používající Tokio pro asynchronní operace |

**Co to nahradilo:** Duplicitní položka pro Rust byla odstraněna, protože používala
zastaralý životní cyklus a neexistující cestu k sourozeneckému serveru. Použijte spustitelné
[řešení v Rustu](./solution/rust/README.md), které volí moderní zjišťování.
Viz [záznam změn z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ohledně odstraněného navázání spojení.

### Začínáme s úplnými příklady

1. **Vyberte preferovaný jazyk** z výše uvedené tabulky
2. **Projděte si soubor s úplným příkladem** a seznamte se s celou implementací
3. **Spusťte příklad** pomocí [`complete_examples.md`](./complete_examples.md)
   nebo podle průvodce řešením v Rustu
4. **Upravte a rozšiřte** příklad pro svůj konkrétní případ použití

Podrobnou dokumentaci ke spouštění a úpravám těchto příkladů najdete zde: **[📖 Dokumentace k úplným příkladům](./complete_examples.md)**

### 💡 Řešení a úplné příklady

| **Složka s řešením** | **Úplné příklady** |
|--------------------|--------------------- |
| Úplná struktura projektu se soubory pro sestavení | Implementace v jediném souboru |
| Připravené ke spuštění včetně závislostí | Ukázky zaměřené na kód |
| Projekt specifický pro daný jazyk | Výuková referenční příručka |
| Nástroje specifické pro daný jazyk | Porovnání napříč jazyky |

Oba přístupy jsou užitečné – použijte **složku s řešením** pro úplné projekty a **úplné příklady** pro výuku a jako referenci.

## Klíčová shrnutí

Klíčová shrnutí této kapitoly týkající se klientů jsou následující:

- Lze je použít ke zjišťování i volání funkcí serveru.
- Mohou spustit server současně se svým vlastním spuštěním (jako v této kapitole,) ale klienti se mohou připojit i k již spuštěným serverům.
- Jsou skvělým způsobem, jak otestovat funkce serveru ve srovnání s alternativami, jako je Inspector popsaný v předchozí kapitole.

## Ověřte si své znalosti

Proč vypsat nástroje ještě před voláním některého z nich? Seznam klientovi sdělí, které nástroje jsou
dostupné a jaký vstup každý z nich očekává.

## Další zdroje

- [Vytváření klientů v MCP](https://modelcontextprotocol.io/quickstart/client)

## Ukázky

- [Kalkulačka v Java](../samples/java/calculator/README.md)
- [Kalkulačka v .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka v JavaScriptu](../samples/javascript/README.md)
- [Kalkulačka v TypeScriptu](../samples/typescript/README.md)
- [Kalkulačka v Pythonu](../../../../03-GettingStarted/samples/python)
- [Kalkulačka v Rustu](../../../../03-GettingStarted/samples/rust)

## Co dál

- Dále: [Vytvoření klienta s LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->