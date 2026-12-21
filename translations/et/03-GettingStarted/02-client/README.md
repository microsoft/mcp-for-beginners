# Kliendi loomine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja. **Hinnanguline kestus:** 45–90 minutit, seadistusaega arvestamata.
**Eeldus:** [Teie esimene server](../01-first-server/README.md).

**Teekond:** [Eelmine: esimene server](../01-first-server/README.md) |
[Järgmine: LLM-iga klient](../03-llm-client/README.md).

Kliendid on kohandatud rakendused või skriptid, mis suhtlevad MCP-serveriga otse, et taotleda ressursse, tööriistu ja viipasid. Erinevalt inspekteerimistööriista kasutamisest, mis pakub serveriga suhtlemiseks graafilist liidest, võimaldab oma kliendi kirjutamine programmilist ja automatiseeritud suhtlust. See annab arendajatele võimaluse integreerida MCP võimalused oma töövoogudesse, automatiseerida ülesandeid ning luua konkreetsetele vajadustele kohandatud lahendusi.

## Ülevaade

Selles õppetunnis tutvustatakse klientide mõistet mudeli konteksti protokolli (MCP) ökosüsteemis. Õpid kirjutama oma kliendi ja ühendama selle MCP-serveriga.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- mõista, mida klient teha saab.
- kirjutada oma kliendi.
- ühendada kliendi MCP-serveriga ja seda katsetada, et kontrollida, kas server töötab ootuspäraselt.

## Mida on kliendi kirjutamiseks vaja?

Kliendi kirjutamiseks tuleb teha järgmist:

- **Importida õiged teegid**. Kasutad sama teeki nagu varem, kuid teisi konstruktsioone.
- **Luua kliendi eksemplar**. Selleks tuleb luua kliendi eksemplar ja ühendada see valitud transpordimeetodiga.
- **Otsustada, milliseid ressursse loetleda**. MCP-server sisaldab ressursse, tööriistu ja viipasid; pead otsustama, milliseid neist loetleda.
- **Integreerida klient hostrakendusse**. Kui tead serveri võimalusi, pead integreerima need oma hostrakendusse, et kasutaja viiba või muu käsu sisestamisel käivitataks vastav serveri funktsioon.

Nüüd, kui oleme üldjoontes aru saanud, mida tegema hakkame, vaatame järgmisena näidet.

### Milline päring tuleb esimesena?

selles `2026-07-28` pole `initialize` käepigistust ega nõutavat esimest väljakutset.
Iga päring sisaldab oma protokolliversiooni ja kliendi võimalusi `_meta`,
seega sobivad esimeseks päringuks mõlemad variandid:

| Esimene päring | Kui klient selle valib | Mida server tagastab |
| --- | --- | --- |
| `server/discover` | See soovib enne millegi muu tegemist teada saada toetatud versioonid ja serveri võimalused. | `supportedVersions`, võimalused ja serveri teabe. |
| `tools/list` (või mis tahes muu tavaline päring) | See juba teab, millist versiooni soovib. | Tavalise päringu tulemus või `-32022` koos toetatud versioonidega, kui versioon ei sobi. |

Serverid PEAVAD rakendama meetodit `server/discover`; kliendid VÕIVAD seda kasutada. Mitmed allpool toodud
näited teevad esmalt avastuspäringu; see on nende klientide valik, mitte
protokollireegel. Toiming `first-request-without-discovery` samm
[3.17 juhtmeta vestluse väljavõttes](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) tõestab, et
ka teine järjestus töötab päris serveriga.

Kui soovid vabatahtlikult harjutada kohaliku koodi ja protsessiõigustega, proovi
[Pythoni stdio koodiotsingu harjutust](./solution/python/code-lookup/README.md).
See kasutab ajutist hoidlat ega vaja mudelit ega pilvekontot.

### Näidisklient

Vaatame seda näidisklienti:

### TypeScript

See täielik klient käivitatakse käsuga `solution/typescript` pärast `npm ci` ja `npm run build`:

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

Sisse kantud kliendi `for...in` tsükkel kuvab resursiindekseid, mitte ressursside
nimesid. Kui server ei loetle ühtegi konkreetset ressurssi, siis ressursside indekseid ei kuvata; mallid loetletakse eraldi.
ressursse loetleda ei saa; mallid loetletakse eraldi.

## Harjutus: kliendi kirjutamine

Nagu eespool öeldud, võtame koodi rahulikult läbi; soovi korral võid kõike ka ise kaasa kirjutada.
Vali üks keel. Järgmised koodinäited täiendavad üksteist; Pythoni puhul
paiguta loendi- ja väljakutsekood ühendatud `async with`
ploki sisse, enne selle lõppu. Lingitud lahendused sisaldavad täielikke faile.

### -1- Teekide importimine

Impordi kliendi- ja transporditeegid. Kasutades **stdio-t**, käivitab klient
kohaliku serveri ning vahetab sõnumeid standardse sisendi ja väljundi kaudu.
Eraldi hostitud serveri kohta vaata
[voogedastatavat HTTP-d](../06-http-streaming/README.md). Vanem HTTP+SSE
transport on aegunud; ära kasuta seda uutes teostustes.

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

Java puhul loote kliendi, mis ühendub eelmises harjutuses loodud MCP-serveriga. Kasutades sama Java Spring Booti projekti struktuuri, mida kirjeldati juhendis [MCP-serveriga alustamine](../../../../03-GettingStarted/01-first-server/solution/java), loo uus Java klass nimega `SDKClient` kausta `src/main/java/com/microsoft/mcp/sample/client/` ja lisa järgmised impordid:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Lisa järgmised sõltuvused oma `Cargo.toml` faili.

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

Seejärel saad vajalikud teegid kliendikoodi importida.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Jätkame kliendi loomisega.

### -2- Kliendi ja transpordi loomine

Peame looma transpordi ja kliendi eksemplari:

#### TypeScript

Määra versioon selgesõnaliselt. `connect()` teeb `server/discover`; kui server seda versiooni ei paku, siis päring nurjub, mitte ei lähe vaikselt üle vanemale versioonile.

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

Selles näites `StdioServerParameters` määrab serveriprotsessi.
`main` ühendab kliendi, saadab avastuspäringu, valideerib vastuse
ja võtab kasutusele serveri reklaamitud võimalused. Sisenemispunkt käivitatakse `main`
käsuga `asyncio.run`.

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

Eelnevas koodis tegime järgmist:

- Importisime vajalikud teegid.
- Lõime stdio-transpordi ja kliendi `mcpClient`. Viimast kasutame MCP-serveri funktsioonide loetlemiseks ja käivitamiseks.

Argument viitab kompileeritud serveri DLL-ile. Kliendi käivitamiseks koosta kõigepealt kõrvalasuv
[serveri projekt](./solution/server/README.md) .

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

Eelnevas koodis tegime järgmist:

- Lõime peameetodi, mis seadistab Streamable HTTP-transpordi aadressiga `http://localhost:8080`; see suhtleb serveri MCP vaike-otspunktiga, `/mcp`.
- Lõime kliendiklassi, mis võtab transpordi konstruktoriparameetrina.
- Loo ametliku SDK `io.modelcontextprotocol.modern` paketi abil sünkroonne klient ja avasta `2026-07-28`.
- Kasuta `HttpClientMcpTransport` päringupõhist Streamable HTTP-d ilma pärandalgseadistuse või protokolliseanssideta.

#### Rust

Sisse kantud Rusti klient käivitab serveri asukohast `03-GettingStarted/01-first-server/solution/rust`. See kasutab avastamist, kus `2026-07-28` on ainus eelistatud versioon.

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

### -3- Serveri funktsioonide loetlemine

Nüüd on meil klient, mis saab programm käivitamisel ühenduda. See ei loetle aga veel oma funktsioone, nii et teeme seda järgmisena:

#### TypeScript

Uuri serveri reklaamitud funktsioone:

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

Siin loetleme saadaolevad ressursid, `list_resources()` tööriistad `list_tools` ja kuvame need.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Ülal on näide sellest, kuidas serveri tööriistu loetleda. Seejärel kuvame iga tööriista nime.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Eelnevas koodis tegime järgmist:

- Kutsusime `client.tools().list()` serveri tööriistade hankimiseks.
- Saime `ListToolsResult` , mis sisaldab kõigi tööriistade teavet, sealhulgas nende nimesid, kirjeldusi ja sisendskeeme.

Protokoll ei defineeri enam meetodit `ping`. Versioonitoe või võimaluste kontrollimiseks kutsu `server/discover`.

Suurepärane, nüüd oleme kõik funktsioonid kätte saanud. Millal neid kasutada? See klient on üsna lihtne, sest peame funktsioone selgesõnaliselt kutsuma, kui neid vajame. Järgmises peatükis loome keerukama kliendi, millel on juurdepääs oma suurele keelemudelile ehk LLM-ile. Praegu vaatame aga, kuidas serveri funktsioone käivitada:

#### Rust

Funktsioonis `main` loe pärast kliendi ühendamist serveri teave ja loetle mõned selle funktsioonid. Käepigistust pole; iga päring sisaldab oma protokolli metaandmeid. `initialize` kõik päringud sisaldavad oma protokolli metaandmeid.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Funktsioonide käivitamine

Funktsioonide käivitamiseks peame tagama, et määrame õiged argumendid ja mõnel juhul ka selle funktsiooni nime, mida soovime käivitada.

#### TypeScript

Loe tervitust, hangi ülevaatuse viip ja kutsu liitmisfunktsioon:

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

Eelnevas koodis tegime järgmist:

- Kutsusime ressurssi nimega `greeting` kasutades `read_resource`.
- Käivitasime tööriista nimega `add` kasutades `call_tool`.

#### .NET

1. Lisame tööriista kutsumiseks veidi koodi:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Tulemuse kuvamiseks lisa järgmine kood:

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

Eelnevas koodis tegime järgmist:

- Kutsusime kalkulaatori tööriistu moodsa SDK `client.tool(...).arguments(...).call()` koostajaga.
- Igas tööriistakutses määratakse tööriista nimi ja `Map` sellele tööriistale vajalikest argumentidest koosnev objekt.
- Serveri tööriistad ootavad kindlaid parameetrinimesid, (näiteks matemaatiliste tehete korral "a" ja "b").
- Tulemused tagastatakse `CallToolResult` objektidena, mis sisaldavad serveri vastust.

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

### -5- Kliendi käivitamine

Kliendi käivitamiseks sisesta terminalis järgmine käsk:

#### TypeScript

Käivita asukohast `solution/typescript`:

```sh
npm ci
npm run build
npm run client
```

Klient käivitab kõrvalasuva `build/index.js` serveri; serverit pole vaja eraldi terminalis käivitada.

#### Python

Liigu kausta `solution/python`ja järgi
[seadistamisjuhiseid](./solution/python/README.md), seejärel käivita:

```sh
python client.py
```

#### .NET

Koosta kõrvalasuv [serveri projekt](./solution/server/README.md)ja käivita seejärel
klient asukohast `solution/dotnet`:

```sh
dotnet run
```

#### Java

Veendu kõigepealt, et MCP-server töötab aadressil `http://localhost:8080`. Seejärel käivita klient:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Teise võimalusena saad käivitada lahenduse kaustas oleva täieliku kliendiprojekti `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Liigu kausta `solution/rust`ja järgi
[Rusti seadistusjuhendit](./solution/rust/README.md), seejärel käivita:

```bash
cargo fmt
cargo run
```

## Ülesanne

Selles ülesandes kasutad kliendi loomisel õpitut, kuid lood oma kliendi.

Kasuta järgmist serverit, mida pead oma kliendikoodi kaudu kutsuma. Vaata, kas saad serverile huvitavamaks muutmiseks funktsioone lisada.

### TypeScript

Kasuta ülesandes seda olemasolevat serverit. Lisa veel üks tööriist ja täienda seejärel fikseeritud versiooniga klienti, et see seda kutsuks:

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

Vaata ametlikke näiteid, kuidas lisada [viipasid](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) ja [ressursse](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Vaata ka seda linki, kust leiad juhised [viipade ja ressursside käivitamiseks](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Eelmises [jaotises](../../../../03-GettingStarted/01-first-server)õppisid Rustiga lihtsat MCP-serverit looma. Võid selle arendamist jätkata või vaadata siit veel Rustil põhinevaid MCP-serveri näiteid: [MCP-serveri näited](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Lahendus

Lahenduse **kaust** sisaldab eri keeltes kliente. Mõni neist käivitab
kohaliku serveri, Java klient aga ühendub eraldi käivitatud serveriga.
Võimalused ja seadistus erinevad; järgi oma keele README-faili juhiseid.

### 📁 Lahenduse struktuur

Vali keel [lahenduste loendist](./solution/README.md). Igal lahendusel on
oma projektifailid ja seadistusjuhend. Kaustas `solution/server` on
täiendav .NET-server.

### 🚀 Mida iga lahendus sisaldab

Iga keele lahendus sisaldab projekti või skripti ning README-faili,
kus on seadistamise ja käivitamise juhised.

### 📖 Lahenduste kasutamine

Järgi valitud keele README-faili, et installida sõltuvused ning koostada ja käivitada
klient. **TypeScripti näidisväljund** sisaldab viibaobjekti ja tervitust
malli, ressursi teksti ja tööriista tulemust. Näiteks:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Täieliku dokumentatsiooni ja samm-sammuliste juhiste saamiseks vaadake: **[📖 Lahenduse dokumentatsioon](./solution/README.md)**

## 🎯 Täielikud näited

Need eraldiseisvad näited tutvustavad erinevaid klienditoiminguid. Need ei
rakenda kõik samu funktsioone ega kasuta sama transpordiviisi.

### Saadaolevad täielikud näited

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java klient, mis kasutab Streamable HTTP-d |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Täielik C# klient, mis kasutab stdio-transpordiviisi ja käivitab serveri automaatselt |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScripti klient, mis tutvustab tööriistu, ressurssi ja viipa |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asünkroonne Pythoni klient, mis kasutab kõigi saadaolevate tööriistade loetlemiseks lehekülgede kaupa päringute kursoreid |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Praegune Rusti klient, mis kasutab asünkroonseteks toiminguteks Tokiot |

**Mis selle asendas:** Duplikaatne Rusti kirje eemaldati, kuna see kasutas
pärand-elutsüklit ja olematut serveri kõrvalteed. Kasutage käivitatavat
[Rusti lahendust](./solution/rust/README.md), mis kasutab nüüdisaegset tuvastamist.
Vaadake [2026-07-28 muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
eemaldatud käepigistuse kohta.

### Täielike näidetega alustamine

1. **Valige eelistatud keel** ülaltoodud tabelist
2. **Tutvuge täieliku näitefailiga** et mõista terviklikku teostust
3. **Käivitage näide** kasutades [`complete_examples.md`](./complete_examples.md)
   või Rusti lahenduse juhendit
4. **Muutke näidet ja laiendage seda** oma konkreetse kasutusjuhtumi jaoks

Üksikasjaliku dokumentatsiooni saamiseks nende näidete käivitamise ja kohandamise kohta vaadake: **[📖 Täielike näidete dokumentatsioon](./complete_examples.md)**

### 💡 Lahendus ja täielikud näited

| **Lahenduse kaust** | **Täielikud näited** |
|--------------------|--------------------- |
| Täielik projekti struktuur koos järkude koostamise failidega | Ühe failiga teostused |
| Valmis käivitamiseks koos sõltuvustega | Keskendunud koodinäited |
| Keelepõhine projekt | Õppematerjal |
| Keelepõhised tööriistad | Keelteülene võrdlus |

Mõlemad lähenemisviisid on kasulikud – kasutage **lahenduse kausta** täielike projektide jaoks ja **täielikke näiteid** õppimiseks ja viitematerjalina.

## Peamised järeldused

Selle peatüki peamised järeldused klientide kohta on järgmised:

- Saab kasutada serveri funktsioonide avastamiseks ja käivitamiseks.
- Saab serveri käivitada samal ajal, kui see ise käivitub (nagu selles peatükis) kuid kliendid saavad ühenduda ka juba töötavate serveritega.
- See on suurepärane viis serveri võimaluste proovimiseks kõrvuti alternatiividega, näiteks Inspectoriga, mida kirjeldati eelmises peatükis.

## Kontrolli oma arusaamist

Miks loetleda tööriistad enne ühe väljakutsumist? Loend ütleb kliendile, millised tööriistad on
saadaval ja millist sisendit iga tööriist ootab.

## Lisamaterjalid

- [Klientide loomine MCP-s](https://modelcontextprotocol.io/quickstart/client)

## Näidised

- [Java kalkulaator](../samples/java/calculator/README.md)
- [.NET-i kalkulaator](../../../../03-GettingStarted/samples/csharp)
- [JavaScripti kalkulaator](../samples/javascript/README.md)
- [TypeScripti kalkulaator](../samples/typescript/README.md)
- [Pythoni kalkulaator](../../../../03-GettingStarted/samples/python)
- [Rusti kalkulaator](../../../../03-GettingStarted/samples/rust)

## Mis edasi

- Järgmisena: [LLM-iga kliendi loomine](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->