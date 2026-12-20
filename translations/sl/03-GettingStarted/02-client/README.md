# Ustvarjanje odjemalca

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna. **Predvideni čas:** 45–90 minut, brez časa za pripravo.
**Predpogoj:** [Vaš prvi strežnik](../01-first-server/README.md).

**Pot:** [Prejšnje: Prvi strežnik](../01-first-server/README.md) |
[Naslednje: Odjemalec z LLM](../03-llm-client/README.md).

Odjemalci so aplikacije ali skripti po meri, ki neposredno komunicirajo s strežnikom MCP ter zahtevajo vire, orodja in pozive. Za razliko od uporabe orodja inspector, ki ponuja grafični vmesnik za interakcijo s strežnikom, vam pisanje lastnega odjemalca omogoča programske in avtomatizirane interakcije. Tako lahko razvijalci vključijo zmogljivosti MCP v svoje delovne procese, avtomatizirajo opravila in ustvarijo rešitve po meri, prilagojene konkretnim potrebam.

## Pregled

Ta lekcija predstavi pojem odjemalcev v ekosistemu (MCP) . Naučili se boste napisati lastnega odjemalca in ga povezati s strežnikom MCP.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Razumeti, kaj lahko počne odjemalec.
- Napisati lastnega odjemalca.
- Povezati in preizkusiti odjemalca s strežnikom MCP ter preveriti, ali strežnik deluje po pričakovanjih.

## Kaj potrebujemo za pisanje odjemalca?

Za pisanje odjemalca boste morali narediti naslednje:

- **Uvoziti ustrezne knjižnice**. Uporabili boste isto knjižnico kot prej, le druge konstrukte.
- **Ustvariti primerek odjemalca**. Ustvariti boste morali primerek odjemalca in ga povezati z izbranim načinom prenosa.
- **Odločiti se, katere vire boste prikazali**. Strežnik MCP ponuja vire, orodja in pozive; odločiti se morate, katere boste prikazali.
- **Vključiti odjemalca v gostiteljsko aplikacijo**. Ko poznate zmožnosti strežnika, ga morate vključiti v gostiteljsko aplikacijo, tako da se ob uporabnikovem vnosu poziva ali drugega ukaza prikliče ustrezna funkcija strežnika.

Zdaj, ko na visoki ravni razumemo, kaj bomo počeli, si v nadaljevanju oglejmo primer.

### Katera zahteva pride prva?

V `2026-07-28` ni rokovanja in ni zahtevana nobena `initialize` prva zahteva.
Vsaka zahteva vsebuje svojo različico protokola in zmožnosti odjemalca v `_meta`,
zato sta obe naslednji možnosti veljavni kot prvi zahtevi:

| Prva zahteva | Kdaj jo izbere odjemalec | Kaj vrne strežnik |
| --- | --- | --- |
| `server/discover` | Preden naredi kar koli drugega, želi pridobiti podprte različice in zmožnosti strežnika. | `supportedVersions`, zmožnosti in informacije o strežniku. |
| `tools/list` (ali katera koli druga običajna zahteva) | Različico, ki jo želi uporabiti, že pozna. | Običajni rezultat ali `-32022` s podprtimi različicami, če je različica napačna. |

Strežniki MORAJO implementirati `server/discover`; odjemalci ga LAHKO pokličejo. Nekateri od
spodnjih primerov najprej izvedejo odkrivanje; to je odločitev teh odjemalcev, ne
pravilo protokola. Korak `first-request-without-discovery` v
[transkriptu komunikacije različice 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dokazuje, da
drugi vrstni red deluje tudi z resničnim strežnikom.

Za neobvezno vajo z lokalno kodo in dovoljenji procesov poskusite
[vajo iskanja kode Python prek stdio](./solution/python/code-lookup/README.md).
Uporablja začasni repozitorij in ne zahteva modela ali računa v oblaku.

### Primer odjemalca

Oglejmo si ta primer odjemalca:

### TypeScript

Ta popoln odjemalec se zažene iz `solution/typescript` za `npm ci` in `npm run build`:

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

Odjemalčeva različica v repozitoriju `for...in` zanke izpiše indekse virov, ne pa imen virov. Če strežnik ne vrne nobenega konkretnega
vira, ne izpiše nobenega indeksa virov; predloge so navedene ločeno.
Predloge so navedene ločeno.

## Vaja: Pisanje odjemalca

Kot smo omenili, si vzemimo čas za razlago kode, vi pa lahko medtem tudi sami pišete kodo.
Izberite en jezik. Naslednji izseki se nadgrajujejo drug na drugega; pri Pythonu
vstavite izseke za prikaz in klic znotraj povezanega `async with`
bloka, preden se ta konča. Povezane rešitve vsebujejo celotne datoteke.

### -1- Uvoz knjižnic

Uvozite knjižnici za odjemalca in prenos. Pri **stdio**, odjemalec zažene
lokalni strežnik in izmenjuje sporočila prek standardnega vhoda in izhoda.
Za strežnik, ki gostuje ločeno, glejte
[Streamable HTTP](../06-http-streaming/README.md). Starejši prenos HTTP+SSE
je zastarel; ne uporabljajte ga v novih implementacijah.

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

V Javi boste ustvarili odjemalca, ki se poveže s strežnikom MCP iz prejšnje vaje. Uporabite enako strukturo projekta Java Spring Boot kot v [Uvodu v strežnik MCP](../../../../03-GettingStarted/01-first-server/solution/java)in ustvarite nov razred Java z imenom `SDKClient` v mapi `src/main/java/com/microsoft/mcp/sample/client/` ter dodajte naslednje uvoze:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Naslednje odvisnosti boste morali dodati v datoteko `Cargo.toml` .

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

Nato lahko v kodo odjemalca uvozite potrebne knjižnice.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Nadaljujmo z ustvarjanjem primerkov.

### -2- Ustvarjanje primerkov odjemalca in prenosa

Ustvariti bomo morali primerek prenosa in primerek odjemalca:

#### TypeScript

Izrecno določite različico. `connect()` izvede `server/discover`; če strežnik te različice ne ponuja, zahteva ne uspe, namesto da bi se tiho uporabila starejša različica.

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

V tem primeru `StdioServerParameters` določa strežniški proces.
`main` poveže odjemalca, pošlje zahtevo za odkrivanje, preveri odgovor
in prevzame oglaševane zmožnosti strežnika. Vstopna točka se zažene `main`
z `asyncio.run`.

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

V zgornji kodi smo:

- Uvozili potrebne knjižnice.
- Ustvarili prenos stdio in odjemalca `mcpClient`. Slednjega bomo uporabili za prikaz in priklic funkcij strežnika MCP.

Argument kaže na prevedeno DLL-datoteko strežnika. Pred zagonom tega odjemalca zgradite sosednji
[projekt strežnika](./solution/server/README.md) .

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

V zgornji kodi smo:

- Ustvarili glavno metodo, ki nastavi prenos Streamable HTTP, usmerjen na `http://localhost:8080`; ta komunicira s privzeto končno točko MCP strežnika, `/mcp`.
- Ustvarili razred odjemalca, ki kot parameter konstruktorja prejme prenos.
- Ustvarite sinhronega odjemalca iz paketa uradnega SDK-ja `io.modelcontextprotocol.modern` in izvedite odkrivanje `2026-07-28`.
- Uporabite `HttpClientMcpTransport` za prenos Streamable HTTP za vsako zahtevo, brez podedovane inicializacije ali protokolnih sej.

#### Rust

Odjemalec Rust, vključen v repozitorij, zažene strežnik iz `03-GettingStarted/01-first-server/solution/rust`. Odkrivanje izvede z uporabo `2026-07-28` kot edine prednostne različice.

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

### -3- Prikaz funkcij strežnika

Zdaj imamo odjemalca, ki se lahko poveže, ko se program zažene. Vendar njegovih funkcij še ne prikaže, zato to naredimo zdaj:

#### TypeScript

Preglejte oglaševane funkcije strežnika:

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

Tukaj prikažemo razpoložljive vire, `list_resources()` orodja `list_tools` in jih izpišemo.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Zgornji primer prikazuje, kako lahko prikažemo orodja na strežniku. Nato izpišemo ime vsakega orodja.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

V zgornji kodi smo:

- Poklicali `client.tools().list()` za pridobitev orodij strežnika.
- Prejeli `ListToolsResult` , ki vsebuje podatke o vseh orodjih, vključno z njihovimi imeni, opisi in vhodnimi shemami.

Protokol ne določa več `ping`. Če želite preveriti podporo različic ali zmožnosti, pokličite `server/discover`.

Odlično, zdaj smo zajeli vse funkcije. Kdaj jih torej uporabimo? Ta odjemalec je precej preprost: funkcije moramo izrecno poklicati, ko jih želimo uporabiti. V naslednjem poglavju bomo ustvarili naprednejšega odjemalca, ki bo imel dostop do lastnega velikega jezikovnega modela (LLM). Za zdaj pa si oglejmo, kako lahko prikličemo funkcije na strežniku:

#### Rust

V funkciji `main` po povezavi odjemalca preberite podatke o strežniku in prikažite nekatere njegove funkcije. Rokovanja ni; vsaka zahteva vsebuje lastne metapodatke protokola. `initialize` Vsaka zahteva vsebuje lastne metapodatke protokola.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Priklic funkcij

Za priklic funkcij moramo navesti ustrezne argumente, v nekaterih primerih pa tudi ime funkcije, ki jo želimo priklicati.

#### TypeScript

Preberite pozdrav, pridobite poziv za pregled in pokličite seštevanje:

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

V zgornji kodi smo:

- Poklicali vir z imenom `greeting` z uporabo `read_resource`.
- Priklicali orodje z imenom `add` z uporabo `call_tool`.

#### .NET

1. Dodajmo kodo za klic orodja:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Za izpis rezultata uporabite naslednjo kodo:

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

V zgornji kodi smo:

- Poklicali orodja kalkulatorja z uporabo sodobnega SDK-jevega `client.tool(...).arguments(...).call()` gradnika.
- Vsak klic orodja določa ime orodja in `Map` argumentov, ki jih orodje zahteva.
- Orodja strežnika pričakujejo določena imena parametrov (na primer »a« in »b« za matematične operacije).
- Rezultati so vrnjeni kot `CallToolResult` objekti, ki vsebujejo odgovor strežnika.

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

### -5- Zagon odjemalca

Za zagon odjemalca v terminal vnesite naslednji ukaz:

#### TypeScript

V mapi `solution/typescript`zaženite:

```sh
npm ci
npm run build
npm run client
```

Odjemalec zažene svoj sosednji `build/index.js` strežnik; ločeno terminalsko okno za strežnik ni potrebno.

#### Python

V mapi `solution/python`sledite
[navodilom za namestitev](./solution/python/README.md)in nato zaženite:

```sh
python client.py
```

#### .NET

Zgradite sosednji [projekt strežnika](./solution/server/README.md)in nato zaženite
odjemalca iz `solution/dotnet`:

```sh
dotnet run
```

#### Java

Najprej preverite, ali strežnik MCP deluje na `http://localhost:8080`. Nato zaženite odjemalca:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Lahko pa zaženete celoten projekt odjemalca, ki je na voljo v mapi z rešitvijo `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

V mapi `solution/rust`sledite
[navodilom za nastavitev Rust](./solution/rust/README.md)in nato zaženite:

```bash
cargo fmt
cargo run
```

## Naloga

V tej nalogi boste uporabili naučeno pri ustvarjanju odjemalca, vendar boste ustvarili svojega.

Uporabite lahko ta strežnik in ga pokličete s kodo odjemalca. Poskusite strežniku dodati še več funkcij, da bo zanimivejši.

### TypeScript

Za nalogo uporabite ta trenutni strežnik. Dodajte še eno orodje, nato pa razširite odjemalca z določeno različico, da ga bo poklical:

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

V uradnih primerih si oglejte, kako dodati [pozive](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) in [vire](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Oglejte si tudi to povezavo, kjer je opisano, kako priklicati [pozive in vire](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

V [prejšnjem razdelku](../../../../03-GettingStarted/01-first-server)ste se naučili ustvariti preprost strežnik MCP z jezikom Rust. Lahko ga še nadgradite ali pa si ogledate to povezavo za več primerov strežnikov MCP v Rustu: [Primeri strežnikov MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Rešitev

Mapa **z rešitvami** vsebuje odjemalce za posamezne jezike. Nekateri zaženejo
lokalni strežnik, odjemalec Java pa se poveže z ločeno zagnanim strežnikom.
Zmožnosti in nastavitve se razlikujejo; upoštevajte datoteko README za izbrani jezik.

### 📁 Struktura rešitve

Izberite jezik v [kazalu rešitev](./solution/README.md). Vsaka rešitev
ima lastne projektne datoteke in navodila za namestitev. Mapa `solution/server` vsebuje dodaten strežnik .NET.
vsebuje dodaten strežnik .NET.

### 🚀 Kaj vključuje posamezna rešitev

Rešitev za vsak jezik vključuje projekt ali skript in datoteko README
z navodili za namestitev in zagon.

### 📖 Uporaba rešitev

Upoštevajte datoteko README za izbrani jezik, da namestite odvisnosti ter zgradite in zaženete
odjemalca. **Primer izhoda TypeScript** vključuje objekt poziva in pozdrav
predlogo, besedilo vira in rezultat orodja. Na primer:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Celotno dokumentacijo in navodila po korakih najdete tukaj: **[📖 Dokumentacija rešitve](./solution/README.md)**

## 🎯 Celoviti primeri

Ti samostojni primeri ponazarjajo različne operacije odjemalcev. Ne
implementirajo vsi enakih funkcij ali uporabljajo enakega načina prenosa.

### Razpoložljivi celoviti primeri

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Odjemalec Java, ki uporablja Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Celovit odjemalec C# ki uporablja prenos stdio s samodejnim zagonom strežnika |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Odjemalec TypeScript, ki prikazuje orodja, vir in poziv |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asinhroni odjemalec Python, ki sledi kazalcem za paginacijo in našteje vsa razpoložljiva orodja |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Sodoben odjemalec Rust, ki za asinhrone operacije uporablja Tokio |

**Kaj je to nadomestilo:** Podvojeni seznam Rust je bil odstranjen, ker je uporabljal
zastarel življenjski cikel in neobstoječo pot do strežnika v isti nadrejeni mapi. Uporabite izvedljivo
[rešitev Rust](./solution/rust/README.md), ki izbere sodobno odkrivanje.
Oglejte si [dnevnik sprememb z dne 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
za odstranjeno rokovanje ob vzpostavitvi povezave.

### Uvod v celovite primere

1. **Izberite želeni jezik** iz zgornje tabele
2. **Preglejte celotno datoteko s primerom** in spoznajte celotno izvedbo
3. **Zaženite primer** z uporabo [`complete_examples.md`](./complete_examples.md)
   ali vodnika za rešitev Rust
4. **Prilagodite in razširite** primer za svoj konkretni primer uporabe

Podrobno dokumentacijo o zagonu in prilagajanju teh primerov najdete tukaj: **[📖 Dokumentacija celovitih primerov](./complete_examples.md)**

### 💡 Rešitev ali celoviti primeri

| **Mapa z rešitvijo** | **Celoviti primeri** |
|--------------------|--------------------- |
| Celotna struktura projekta z datotekami za gradnjo | Izvedbe v eni datoteki |
| Pripravljeno za zagon z odvisnostmi | Osredotočeni primeri kode |
| Projekt za posamezen jezik | Izobraževalno gradivo |
| Orodja za posamezne jezike | Primerjava med jeziki |

Oba pristopa sta koristna – uporabite **mapo z rešitvijo** za celotne projekte, **celovite primere** pa za učenje in kot referenco.

## Ključne ugotovitve

Ključne ugotovitve tega poglavja o odjemalcih so:

- Omogočajo tako odkrivanje strežniških funkcij kot tudi njihovo klicanje.
- Strežnik lahko zaženejo med svojim zagonom (kot v tem poglavju,) lahko pa se odjemalci povežejo tudi z že delujočimi strežniki.
- So odličen način za preizkušanje zmogljivosti strežnika poleg drugih možnosti, kot je Inspector, opisan v prejšnjem poglavju.

## Preverite svoje razumevanje

Zakaj je treba orodja našteti, preden pokličemo eno od njih? Seznam odjemalcu pove, katera orodja so
na voljo in kakšen vhod pričakuje posamezno orodje.

## Dodatni viri

- [Izdelava odjemalcev v MCP](https://modelcontextprotocol.io/quickstart/client)

## Primeri

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Kaj sledi

- Naslednje: [Ustvarjanje odjemalca z LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->