# Crearea unui client

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Durată estimată:** 45–90 de minute, fără a include configurarea.
**Condiție prealabilă:** [Primul tău server](../01-first-server/README.md).

**Parcurs:** [Anterior: Primul server](../01-first-server/README.md) |
[Următorul: Client cu un LLM](../03-llm-client/README.md).

Clienții sunt aplicații sau scripturi personalizate care comunică direct cu un server MCP pentru a solicita resurse, instrumente și prompturi. Spre deosebire de folosirea instrumentului inspector, care oferă o interfață grafică pentru interacțiunea cu serverul, scrierea propriului client permite interacțiuni programatice și automatizate. Astfel, dezvoltatorii pot integra capabilitățile MCP în propriile fluxuri de lucru, pot automatiza sarcini și pot crea soluții personalizate, adaptate unor nevoi specifice.

## Prezentare generală

Această lecție prezintă conceptul de clienți în ecosistemul Protocolului de context al modelului (MCP) . Vei învăța cum să-ți scrii propriul client și să-l conectezi la un server MCP.

## Obiective de învățare

La sfârșitul acestei lecții, vei putea:

- Să înțelegi ce poate face un client.
- Să-ți scrii propriul client.
- Să conectezi și să testezi clientul cu un server MCP pentru a te asigura că acesta din urmă funcționează conform așteptărilor.

## Ce presupune scrierea unui client?

Pentru a scrie un client, va trebui să faci următoarele:

- **Importă bibliotecile potrivite**. Vei folosi aceeași bibliotecă ca înainte, dar alte construcții.
- **Instanțiază un client**. Aceasta presupune crearea unei instanțe de client și conectarea acesteia la metoda de transport aleasă.
- **Decide ce resurse să enumeri**. Serverul tău MCP include resurse, instrumente și prompturi; trebuie să decizi pe care dintre acestea să le enumeri.
- **Integrează clientul într-o aplicație gazdă**. După ce cunoști capabilitățile serverului, trebuie să-l integrezi în aplicația gazdă, astfel încât funcția corespunzătoare a serverului să fie apelată atunci când un utilizator introduce un prompt sau o altă comandă.

Acum că înțelegem, la nivel general, ce urmează să facem, să vedem un exemplu.

### Care solicitare vine prima?

În `2026-07-28` nu există `initialize` niciun handshake și niciun apel inițial obligatoriu.
Fiecare solicitare include versiunea protocolului și capabilitățile clientului în `_meta`,
așadar, ambele variante sunt solicitări inițiale valide:

| Prima solicitare | Când clientul o alege | Ce returnează serverul |
| --- | --- | --- |
| `server/discover` | Dorește să afle versiunile acceptate și capabilitățile serverului înainte de orice altceva. | `supportedVersions`, capabilitățile și informațiile despre server. |
| `tools/list` (sau orice altă solicitare obișnuită) | Știe deja ce versiune dorește. | Rezultatul obișnuit sau `-32022` cu versiunile acceptate, dacă versiunea este greșită. |

Serverele TREBUIE să implementeze `server/discover`; clienții POT să o apeleze. Mai multe dintre exemplele de mai jos fac mai întâi descoperirea; este o alegere a acelor clienți, nu o
regulă a protocolului. Pasul
din `first-request-without-discovery` transcrierea de pe fir 3.17
[demonstrează că și cealaltă ordine funcționează cu un server real.](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) Pentru exerciții opționale cu cod local și permisiuni de proces, încearcă
exercițiul de căutare a codului prin stdio în Python

Acesta folosește un depozit temporar și nu necesită un model sau un cont cloud.
[Un client exemplu](./solution/python/code-lookup/README.md).
Să aruncăm o privire asupra acestui client exemplu:

### TypeScript

Acest client complet rulează din

### după

și `solution/typescript` Clientul inclus în depozit `npm ci` bucla afișează indexurile resurselor, nu numele acestora. Nu afișează niciun index de resursă când serverul nu enumeră resurse concrete; șabloanele sunt enumerate separat. `npm run build`:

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

Exercițiu: Scrierea unui client `for...in` Așa cum am menționat mai sus, să explicăm codul pe îndelete; dacă dorești, poți scrie codul în paralel cu noi.
Alege un limbaj. Următoarele fragmente se construiesc unul pe baza celuilalt; pentru Python, plasează fragmentele de enumerare și apel în blocul conectat, înainte ca acesta să se încheie. Soluțiile accesibile prin link oferă fișiere complete.
-1- Importă bibliotecile

## Importă bibliotecile pentru client și transport. Cu

stdio
un client lansează un server local și schimbă mesaje prin intrarea și ieșirea standard ale acestuia.
Pentru un server găzduit separat, consultă `async with`
Streamable HTTP. Transportul mai vechi HTTP+SSE este depreciat; nu-l folosi pentru implementări noi.

### TypeScript

Python **.NET**, Java
Pentru Java, vei crea un client care se conectează la serverul MCP din exercițiul anterior. Folosind aceeași structură de proiect Java Spring Boot ca în
Noțiuni introductive despre serverul MCP
[, creează o nouă clasă Java numită](../06-http-streaming/README.md)în dosarul
și adaugă următoarele importuri:

#### Rust

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Va trebui să adaugi următoarele dependențe în fișierul

```python
from mcp import Client, StdioServerParameters
```

#### .

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### De acolo, poți importa bibliotecile necesare în codul clientului.

Să trecem la instanțiere. [-2- Instanțierea clientului și a transportului](../../../../03-GettingStarted/01-first-server/solution/java)Va trebui să creăm o instanță a transportului și una a clientului: `SDKClient` TypeScript `src/main/java/com/microsoft/mcp/sample/client/` Fixează explicit revizia.

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### execută

; un server care nu oferă această versiune eșuează, în loc să treacă în mod tacit la o versiune anterioară. `Cargo.toml` Python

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

În acest exemplu,

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

identifică procesul serverului.

### conectează clientul, trimite o solicitare de descoperire, validează răspunsul

și adoptă capabilitățile anunțate de server. Punctul de intrare rulează

#### cu

.NET `connect()` În codul de mai sus am: `server/discover`Importat bibliotecile necesare.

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

#### Creat un transport stdio și un client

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

. Pe acesta din urmă îl vom folosi pentru a enumera și a apela funcții pe serverul MCP. `StdioServerParameters` Argumentul indică un DLL compilat al serverului. Construiește proiectul serverului alăturat
`main` înainte de a rula acest client.
Java `main`
În codul de mai sus am: `asyncio.run`.

#### Creat o metodă principală care configurează un transport Streamable HTTP ce indică spre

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

; acesta comunică cu punctul final MCP implicit al serverului,

- Creat o clasă de client care primește transportul ca parametru al constructorului.
- Creează un client sincron din pachetul `mcpClient`al SDK-ului oficial și efectuează descoperirea

Folosește
[pentru Streamable HTTP la fiecare solicitare, fără inițializare veche sau sesiuni de protocol.](./solution/server/README.md) Rust

#### Clientul Rust inclus în depozit pornește serverul din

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

. Folosește descoperirea, având

- ca unică versiune preferată. `http://localhost:8080`-3- Enumerarea funcțiilor serverului `/mcp`.
- Acum avem un client care se poate conecta dacă programul este rulat. Totuși, acesta nu-și enumeră efectiv funcțiile, așa că să facem asta în continuare:
- TypeScript `io.modelcontextprotocol.modern` Inspectează funcțiile anunțate de server: `2026-07-28`.
- Python `HttpClientMcpTransport` Aici enumerăm resursele disponibile,

#### și instrumentele,

și le afișăm. `03-GettingStarted/01-first-server/solution/rust`.NET `2026-07-28` Mai sus este un exemplu despre cum putem enumera instrumentele de pe server. Apoi afișăm numele fiecărui instrument.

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

### Java

În codul de mai sus am:

#### Apelat

pentru a obține instrumentele serverului.

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Primit un

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

care conține informații despre toate instrumentele, inclusiv numele, descrierile și schemele de intrare ale acestora. `list_resources()` Protocolul nu mai definește `list_tools` . Când trebuie să verifici compatibilitatea versiunii sau capabilitățile, apelează

#### Grozav, acum am înregistrat toate funcțiile. Dar când le folosim? Ei bine, acest client este destul de simplu, în sensul că va trebui să apelăm explicit funcțiile atunci când dorim să le folosim. În capitolul următor, vom crea un client mai avansat, care are acces la propriul model lingvistic de mari dimensiuni, LLM. Deocamdată, să vedem cum putem apela funcțiile serverului:

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Rust

#### În funcția

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

, după ce conectezi clientul, citește informațiile despre server și enumeră câteva dintre funcțiile sale. Nu există niciun

- handshake; fiecare solicitare își include propriile metadate ale protocolului. `client.tools().list()` -4- Apelarea funcțiilor
- Pentru a apela funcțiile, trebuie să ne asigurăm că specificăm argumentele corecte și, în unele cazuri, numele funcției pe care încercăm să o apelăm. `ListToolsResult` TypeScript

Citește mesajul de întâmpinare, obține promptul de revizuire și apelează adunarea: `ping`Python `server/discover`.

În codul de mai sus am:

#### Apelat o resursă numită

folosind `main` Apelat un instrument numit `initialize` folosind

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### .NET

Să adăugăm cod pentru a apela un instrument:

#### Pentru a afișa rezultatul, iată cod care îl procesează:

Java

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### În codul de mai sus am:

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

Apelat instrumentele calculatorului folosind

- constructorul SDK-ului modern. `greeting` Fiecare apel de instrument specifică numele instrumentului și o `read_resource`.
- de argumente necesare instrumentului respectiv. `add` Instrumentele serverului așteaptă nume specifice pentru parametri `call_tool`.

#### precum „a”, „b” pentru operații matematice

1. Rezultatele sunt returnate ca obiecte

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. care conțin răspunsul serverului.

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Rust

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

-5- Rularea clientului

- Pentru a rula clientul, introdu următoarea comandă în terminal: `client.tool(...).arguments(...).call()` TypeScript
- Din `Map` , rulează:
- Clientul pornește serverul alăturat (; nu este nevoie de un terminal separat pentru server.).
- Python `CallToolResult` Din

#### , urmează-i instrucțiunile de configurare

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

### și apoi rulează:

.NET

#### Construiește proiectul serverului alăturat

, apoi rulează `solution/typescript`clientul din

```sh
npm ci
npm run build
npm run client
```

Java `build/index.js` Mai întâi, asigură-te că serverul MCP rulează pe

#### . Apoi rulează clientul:

Alternativ, poți rula proiectul complet al clientului furnizat în dosarul soluției `solution/python`Rust
[Din](./solution/python/README.md), urmează ghidul de configurare Rust

```sh
python client.py
```

#### și apoi rulează:

Temă [În această temă, vei folosi ceea ce ai învățat despre crearea unui client, dar îți vei crea propriul client.](./solution/server/README.md)Iată un server pe care îl poți folosi și pe care trebuie să-l apelezi prin codul clientului tău. Vezi dacă poți adăuga mai multe funcții serverului pentru a-l face mai interesant.
TypeScript `solution/dotnet`:

```sh
dotnet run
```

#### Folosește serverul actual pentru temă. Adaugă un alt instrument, apoi extinde clientul cu revizia fixată pentru a-l apela:

Python `http://localhost:8080`.NET

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Consultă exemplele oficiale pentru a adăuga `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### prompturi

și `solution/rust`resurse
[De asemenea, consultă acest link pentru a vedea cum se apelează](./solution/rust/README.md)prompturi și resurse

```bash
cargo fmt
cargo run
```

## Rust

În

secțiunea anterioară

### , ai învățat să creezi un server MCP simplu cu Rust. Poți continua să construiești pe baza lui sau poți consulta acest link pentru mai multe exemple de servere MCP bazate pe Rust:

Exemple de servere MCP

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

### Soluție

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

### Dosarul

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

soluției [conține clienți specifici fiecărui limbaj. Unii pornesc un server local, în timp ce clientul Java se conectează la un server care rulează separat.](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) Capabilitățile și configurarea diferă; urmează instrucțiunile din README pentru limbajul tău. [📁 Structura soluției](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Alege un limbaj din [indexul soluțiilor](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### . Fiecare soluție are propriile fișiere de proiect și propriul ghid de configurare. Dosarul

conține un server .NET suplimentar. [🚀 Ce include fiecare soluție](../../../../03-GettingStarted/01-first-server)Fiecare soluție specifică unui limbaj include un proiect sau un script și un README [cu instrucțiuni pentru configurare și rulare.](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## 📖 Utilizarea soluțiilor

Urmează instrucțiunile din README pentru limbajul selectat, pentru a instala dependențele, a construi și a rula clientul. **Ieșire exemplu TypeScript** include un obiect prompt și un mesaj de întâmpinare
include un obiect prompt și un mesaj de întâmpinare
include un obiect prompt și un mesaj de întâmpinare

### include un obiect prompt și un mesaj de întâmpinare

include un obiect prompt și un mesaj de întâmpinare [include un obiect prompt și un mesaj de întâmpinare](./solution/README.md)include un obiect prompt și un mesaj de întâmpinare
include un obiect prompt și un mesaj de întâmpinare `solution/server` include un obiect prompt și un mesaj de întâmpinare
include un obiect prompt și un mesaj de întâmpinare

### include un obiect prompt și un mesaj de întâmpinare

include un obiect prompt și un mesaj de întâmpinare
include un obiect prompt și un mesaj de întâmpinare

### include un obiect prompt și un mesaj de întâmpinare

include un obiect prompt și un mesaj de întâmpinare
include un obiect prompt și un mesaj de întâmpinare **include un obiect prompt și un mesaj de întâmpinare** include un obiect prompt și un mesaj de întâmpinare
un șablon, textul unei resurse și rezultatul unui instrument. De exemplu:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Pentru documentația completă și instrucțiuni pas cu pas, consultați: **[📖 Documentația soluției](./solution/README.md)**

## 🎯 Exemple complete

Aceste exemple independente ilustrează diferite operațiuni ale clientului. Ele nu
implementează toate aceleași funcționalități și nu folosesc același transport.

### Exemple complete disponibile

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Client Java care folosește HTTP cu transmitere continuă |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Client C complet# care folosește transportul stdio și pornește automat serverul |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Client TypeScript care demonstrează instrumente, o resursă și un prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Client Python asincron care urmărește cursoarele de paginare pentru a lista toate instrumentele disponibile |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Client Rust actual care folosește Tokio pentru operațiuni asincrone |

**Ce a înlocuit acest lucru:** A doua listare Rust a fost eliminată deoarece folosea
ciclul de viață vechi și o cale inexistentă către un server asociat. Folosiți soluția Rust care poate fi rulată,
[Soluția Rust](./solution/rust/README.md), care folosește descoperirea modernă.
Consultați jurnalul de modificări din [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
pentru detalii despre handshake-ul eliminat.

### Primii pași cu exemplele complete

1. **Alegeți limbajul preferat** din tabelul de mai sus
2. **Examinați fișierul cu exemplul complet** pentru a înțelege implementarea în întregime
3. **Rulați exemplul** folosind [`complete_examples.md`](./complete_examples.md)
   sau ghidul soluției Rust
4. **Modificați și extindeți** exemplul pentru cazul dvs. de utilizare specific

Pentru documentație detaliată despre rularea și personalizarea acestor exemple, consultați: **[📖 Documentația exemplelor complete](./complete_examples.md)**

### 💡 Soluție versus exemple complete

| **Dosarul soluției** | **Exemple complete** |
|--------------------|--------------------- |
| Structură completă a proiectului cu fișiere de compilare | Implementări într-un singur fișier |
| Gata de rulat, cu dependențele incluse | Exemple de cod axate pe anumite funcționalități |
| Proiect specific limbajului | Referință în scop educativ |
| Instrumente specifice limbajului | Comparație între limbaje |

Ambele abordări sunt valoroase — folosiți **dosarul soluției** pentru proiecte complete și **exemplele complete** pentru învățare și consultare.

## Idei principale

Ideile principale ale acestui capitol despre clienți sunt următoarele:

- Pot fi folosiți atât pentru a descoperi, cât și pentru a invoca funcționalități de pe server.
- Pot porni un server în timp ce pornesc ei înșiși, (ca în acest capitol,) dar clienții se pot conecta și la servere deja pornite.
- Sunt o modalitate excelentă de a testa capabilitățile serverului, pe lângă alternative precum Inspector, prezentat în capitolul anterior.

## Verificați-vă înțelegerea

De ce se listează instrumentele înainte de a apela unul? Lista îi arată clientului ce instrumente sunt
disponibile și ce date de intrare așteaptă fiecare instrument.

## Resurse suplimentare

- [Crearea clienților în MCP](https://modelcontextprotocol.io/quickstart/client)

## Exemple

- [Calculator Java](../samples/java/calculator/README.md)
- [Calculator .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculator JavaScript](../samples/javascript/README.md)
- [Calculator TypeScript](../samples/typescript/README.md)
- [Calculator Python](../../../../03-GettingStarted/samples/python)
- [Calculator Rust](../../../../03-GettingStarted/samples/rust)

## Ce urmează

- În continuare: [Crearea unui client cu un LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->