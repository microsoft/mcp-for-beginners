# Stvaranje klijenta

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna. **Procijenjeno trajanje:** 45–90 minuta, bez vremena za postavljanje.
**Preduvjet:** [Vaš prvi poslužitelj](../01-first-server/README.md).

**Put:** [Prethodno: Prvi poslužitelj](../01-first-server/README.md) |
[Sljedeće: Klijent s LLM-om](../03-llm-client/README.md).

Klijenti su prilagođene aplikacije ili skripte koje izravno komuniciraju s MCP poslužiteljem kako bi zatražili resurse, alate i upite. Za razliku od upotrebe alata za inspekciju, koji pruža grafičko sučelje za interakciju s poslužiteljem, pisanje vlastitog klijenta omogućuje programsku i automatiziranu interakciju. To razvojnim inženjerima omogućuje integraciju mogućnosti MCP-a u vlastite tijekove rada, automatizaciju zadataka i izradu prilagođenih rješenja za određene potrebe.

## Pregled

Ova lekcija predstavlja koncept klijenata u ekosustavu protokola Model Context (MCP) . Naučit ćete napisati vlastiti klijent i povezati ga s MCP poslužiteljem.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Razumjeti što klijent može raditi.
- Napisati vlastiti klijent.
- Povezati klijent s MCP poslužiteljem i testirati ga kako biste provjerili radi li poslužitelj prema očekivanjima.

## Što je potrebno za pisanje klijenta?

Za pisanje klijenta trebat ćete učiniti sljedeće:

- **Uvesti odgovarajuće biblioteke**. Koristit ćete istu biblioteku kao i prije, samo drukčije konstrukte.
- **Instancirati klijenta**. To obuhvaća stvaranje instance klijenta i povezivanje s odabranim načinom prijenosa.
- **Odlučiti koje resurse izlistati**. Vaš MCP poslužitelj ima resurse, alate i upite; trebate odlučiti koje ćete izlistati.
- **Integrirati klijent u aplikaciju domaćina**. Kad saznate koje mogućnosti poslužitelj ima, trebate ih integrirati u aplikaciju domaćina kako bi se, kad korisnik upiše upit ili neku drugu naredbu, pozvala odgovarajuća značajka poslužitelja.

Sad kad na visokoj razini razumijemo što ćemo učiniti, pogledajmo sljedeći primjer.

### Koji se zahtjev šalje prvi?

U `2026-07-28` nema `initialize` rukovanja niti obaveznog prvog poziva.
Svaki zahtjev sadrži svoju verziju protokola i mogućnosti klijenta u `_meta`,
pa su oba sljedeća zahtjeva valjana kao prvi zahtjev:

| Prvi zahtjev | Kad ga klijent odabere | Što poslužitelj vraća |
| --- | --- | --- |
| `server/discover` | Prije bilo čega drugog želi saznati koje su verzije podržane i koje mogućnosti poslužitelj ima. | `supportedVersions`, mogućnosti i informacije o poslužitelju. |
| `tools/list` (ili bilo koji drugi uobičajeni zahtjev) | Već zna koju verziju želi. | Uobičajeni rezultat ili `-32022` s podržanim verzijama ako je verzija pogrešna. |

Poslužitelji MORAJU implementirati `server/discover`; klijenti GA MOGU pozvati. U nekoliko
primjera u nastavku prvo se provodi otkrivanje; to je odabir tih klijenata, a ne
pravilo protokola. Korak `first-request-without-discovery` u
[transkriptu žične komunikacije 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dokazuje da
drugi redoslijed funkcionira i sa stvarnim poslužiteljem.

Za dodatnu vježbu s lokalnim kodom i dopuštenjima procesa isprobajte
[vježbu pronalaženja koda putem Python stdio sučelja](./solution/python/code-lookup/README.md).
Upotrebljava privremeni repozitorij i ne zahtijeva model ni račun u oblaku.

### Primjer klijenta

Pogledajmo ovaj primjer klijenta:

### TypeScript

Ovaj cjeloviti klijent pokreće se iz `solution/typescript` nakon `npm ci` i `npm run build`:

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

Klijent u repozitoriju `for...in` u petlji ispisuje indekse resursa, a ne njihova
imena. Ne ispisuje indekse resursa ako poslužitelj ne izlista nijedan konkretan
resurs; predlošci se izlistavaju zasebno.

## Vježba: Pisanje klijenta

Kao što je već rečeno, objasnit ćemo kod polako; slobodno pišite kod usporedno ako želite.
Odaberite jedan jezik. Sljedeći se isječci nadovezuju jedan na drugi; za Python
smjestite isječke s izlistavanjem i pozivanjem unutar povezanog bloka `async with`
prije njegova završetka. Povezana rješenja sadrže cjelovite datoteke.

### -1- Uvoz biblioteka

Uvezite biblioteke za klijenta i prijenos. Uz **stdio**, klijent pokreće
lokalni poslužitelj i razmjenjuje poruke putem standardnog ulaza i izlaza.
Za poslužitelj koji se zasebno hostira pogledajte
[Streamable HTTP](../06-http-streaming/README.md). Stariji prijenos HTTP+SSE
zastarjel je; nemojte ga upotrebljavati u novim implementacijama.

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

Za Javu ćete izraditi klijenta koji se povezuje s MCP poslužiteljem iz prethodne vježbe. Upotrijebite istu strukturu projekta Java Spring Boot iz odjeljka [Početak rada s MCP poslužiteljem](../../../../03-GettingStarted/01-first-server/solution/java)i izradite novu klasu Java pod nazivom `SDKClient` u mapi `src/main/java/com/microsoft/mcp/sample/client/` te dodajte sljedeće uvoze:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

U datoteku `Cargo.toml` trebate dodati sljedeće ovisnosti.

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

Zatim možete uvesti potrebne biblioteke u kod klijenta.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Prijeđimo na instanciranje.

### -2- Instanciranje klijenta i prijenosa

Trebamo stvoriti instancu prijenosa i instancu klijenta:

#### TypeScript

Izričito navedite reviziju. `connect()` izvodi `server/discover`; ako poslužitelj ne nudi tu verziju, postupak ne uspijeva umjesto da se neprimjetno vrati na stariju verziju.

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

U ovom primjeru `StdioServerParameters` određuje poslužiteljski proces.
`main` povezuje klijenta, šalje zahtjev za otkrivanje, provjerava odgovor
i preuzima oglašene mogućnosti poslužitelja. Ulazna točka pokreće se `main`
pomoću `asyncio.run`.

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

U prethodnom kodu smo:

- Uvezli potrebne biblioteke.
- Izradili stdio prijenos i klijenta `mcpClient`. Potonji ćemo upotrijebiti za izlistavanje i pozivanje značajki na MCP poslužitelju.

Argument upućuje na prevedenu DLL datoteku poslužitelja. Prije pokretanja ovog klijenta izgradite susjedni
[projekt poslužitelja](./solution/server/README.md) .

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

U prethodnom kodu smo:

- Izradili metodu main koja postavlja prijenos Streamable HTTP usmjeren na `http://localhost:8080`; povezuje se sa zadanim krajnjim MCP endpointom poslužitelja, `/mcp`.
- Izradili klasu klijenta koja prima prijenos kao parametar konstruktora.
- Izradite sinkronog klijenta iz paketa `io.modelcontextprotocol.modern` službenog SDK-a i provedite otkrivanje `2026-07-28`.
- Upotrijebite `HttpClientMcpTransport` za prijenos Streamable HTTP po pojedinačnom zahtjevu, bez naslijeđene inicijalizacije ili sesija protokola.

#### Rust

Rust klijent u repozitoriju pokreće poslužitelj iz `03-GettingStarted/01-first-server/solution/rust`. Za otkrivanje upotrebljava `2026-07-28` kao svoju jedinu željenu verziju.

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

### -3- Izlistavanje značajki poslužitelja

Sada imamo klijenta koji se može povezati kad se program pokrene. Međutim, on zapravo ne izlistava značajke, pa ćemo to sada učiniti:

#### TypeScript

Pregledajte oglašene značajke poslužitelja:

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

Ovdje izlistavamo dostupne resurse, `list_resources()` alate `list_tools` i ispisujemo ih.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Gore je prikazan primjer izlistavanja alata na poslužitelju. Zatim ispisujemo naziv svakog alata.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

U prethodnom kodu smo:

- Pozvali `client.tools().list()` kako bismo dohvatili alate poslužitelja.
- Primili smo `ListToolsResult` koji sadrži informacije o svim alatima, uključujući njihove nazive, opise i sheme ulaza.

Protokol više ne definira `ping`. Kad trebate provjeriti podršku za verziju ili mogućnosti, pozovite `server/discover`.

Odlično, sada smo zabilježili sve značajke. Pitanje je: kada ćemo ih upotrijebiti? Ovaj je klijent prilično jednostavan, u smislu da značajke moramo izričito pozvati kad ih želimo upotrijebiti. U sljedećem ćemo poglavlju izraditi napredniji klijent koji ima pristup vlastitom velikom jezičnom modelu (LLM-u). No za sada pogledajmo kako možemo pozvati značajke na poslužitelju:

#### Rust

U funkciji `main` nakon povezivanja klijenta pročitajte informacije o poslužitelju i izlistajte neke njegove značajke. Nema `initialize` rukovanja; svaki zahtjev sadrži vlastite metapodatke protokola.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Pozivanje značajki

Za pozivanje značajki trebamo navesti ispravne argumente i, u nekim slučajevima, naziv značajke koju želimo pozvati.

#### TypeScript

Pročitajte pozdrav, dohvatite upit za pregled i pozovite zbrajanje:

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

U prethodnom kodu smo:

- Pozvali resurs pod nazivom `greeting` pomoću `read_resource`.
- Pozvali alat pod nazivom `add` pomoću `call_tool`.

#### .NET

1. Dodajmo kod za pozivanje alata:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Za ispis rezultata poslužite se ovim kodom:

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

U prethodnom kodu smo:

- Pozvali alate kalkulatora pomoću suvremenog SDK-ova `client.tool(...).arguments(...).call()` graditelja.
- Svaki poziv alata navodi naziv alata i `Map` argumente koje taj alat zahtijeva.
- Alati poslužitelja očekuju određene nazive parametara (kao što su "a" i "b" za matematičke operacije).
- Rezultati se vraćaju kao objekti `CallToolResult` koji sadrže odgovor poslužitelja.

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

### -5- Pokretanje klijenta

Za pokretanje klijenta u terminal upišite sljedeću naredbu:

#### TypeScript

U mapi `solution/typescript`pokrenite:

```sh
npm ci
npm run build
npm run client
```

Klijent pokreće susjedni `build/index.js` poslužitelj; nije potrebno zasebno otvoriti terminal za poslužitelj.

#### Python

U mapi `solution/python`slijedite upute za
[postavljanje](./solution/python/README.md), a zatim pokrenite:

```sh
python client.py
```

#### .NET

Izgradite susjedni [projekt poslužitelja](./solution/server/README.md), a zatim pokrenite
klijenta iz mape `solution/dotnet`:

```sh
dotnet run
```

#### Java

Najprije provjerite radi li vaš MCP poslužitelj na adresi `http://localhost:8080`. Zatim pokrenite klijenta:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Možete i pokrenuti cjeloviti projekt klijenta koji se nalazi u mapi rješenja `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

U mapi `solution/rust`slijedite
[vodič za postavljanje Rust okruženja](./solution/rust/README.md), a zatim pokrenite:

```bash
cargo fmt
cargo run
```

## Zadatak

U ovom ćete zadatku primijeniti naučeno o stvaranju klijenta i izraditi vlastiti klijent.

Možete upotrijebiti ovaj poslužitelj i pozvati ga iz koda klijenta; pokušajte dodati poslužitelju još značajki kako biste ga učinili zanimljivijim.

### TypeScript

Za zadatak upotrijebite ovaj postojeći poslužitelj. Dodajte još jedan alat, a zatim proširite klijenta s fiksiranom verzijom kako bi ga pozivao:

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

U službenim primjerima pogledajte kako dodati [upite](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) i [resurse](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Također pogledajte ovu poveznicu da biste saznali kako pozivati [upite i resurse](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

U [prethodnom odjeljku](../../../../03-GettingStarted/01-first-server)naučili ste izraditi jednostavan MCP poslužitelj pomoću Rusta. Možete nastaviti nadograđivati ga ili pogledati ovu poveznicu za dodatne primjere MCP poslužitelja temeljenih na Rustu: [Primjeri MCP poslužitelja](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Rješenje

Mapa **s rješenjem** sadrži klijente specifične za pojedine jezike. Neki pokreću
lokalni poslužitelj, dok se Java klijent povezuje sa zasebno pokrenutim poslužiteljem.
Mogućnosti i postavljanje razlikuju se; slijedite datoteku README za svoj jezik.

### 📁 Struktura rješenja

Odaberite jezik u [indeksu rješenja](./solution/README.md). Svako rješenje ima
vlastite projektne datoteke i vodič za postavljanje. Mapa `solution/server` sadrži
dodatni poslužitelj za .NET.

### 🚀 Što sadrži svako rješenje

Svako rješenje specifično za određeni jezik sadrži projekt ili skriptu i datoteku README
s uputama za postavljanje i pokretanje.

### 📖 Upotreba rješenja

Slijedite datoteku README za odabrani jezik kako biste instalirali ovisnosti te izgradili i pokrenuli
klijenta. **Primjer izlaza za TypeScript** sadrži objekt upita i pozdrav
predložak, tekst resursa i rezultat alata. Na primjer:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Cjelovitu dokumentaciju i upute korak po korak potražite ovdje: **[📖 Dokumentacija rješenja](./solution/README.md)**

## 🎯 Cjeloviti primjeri

Ovi samostalni primjeri prikazuju različite operacije klijenta. Ne
implementiraju svi iste značajke niti koriste isti transport.

### Dostupni cjeloviti primjeri

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java klijent koji koristi Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Cjeloviti C# klijent koji koristi stdio transport s automatskim pokretanjem poslužitelja |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript klijent koji prikazuje alate, resurs i upit |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asinkroni Python klijent koji prati pokazivače stranica kako bi prikazao sve dostupne alate |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Trenutačni Rust klijent koji koristi Tokio za asinkrone operacije |

**Čime je ovo zamijenjeno:** Dvostruki popis za Rust uklonjen je jer je koristio
zastarjeli životni ciklus i nepostojeću putanju do susjednog poslužitelja. Upotrijebite pokretljivo
[Rust rješenje](./solution/rust/README.md), koje odabire suvremeno otkrivanje.
Pogledajte zapis promjena od [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
za uklonjeno rukovanje rukovanjem.

### Početak rada s cjelovitim primjerima

1. **Odaberite željeni jezik** iz gornje tablice
2. **Pregledajte datoteku s cjelovitim primjerom** kako biste razumjeli cjelokupnu implementaciju
3. **Pokrenite primjer** pomoću [`complete_examples.md`](./complete_examples.md)
   ili vodiča za Rust rješenje
4. **Izmijenite i proširite** primjer za svoj konkretni slučaj upotrebe

Detaljnu dokumentaciju o pokretanju i prilagodbi ovih primjera potražite ovdje: **[📖 Dokumentacija cjelovitih primjera](./complete_examples.md)**

### 💡 Rješenje u odnosu na cjelovite primjere

| **Mapa rješenja** | **Cjeloviti primjeri** |
|--------------------|--------------------- |
| Potpuna struktura projekta s datotekama za izgradnju | Implementacije u jednoj datoteci |
| Spremno za pokretanje s ovisnostima | Usredotočeni primjeri koda |
| Projekt specifičan za jezik | Edukativni referentni materijal |
| Alati specifični za jezik | Usporedba među jezicima |

Oba su pristupa korisna – koristite **mapu rješenja** za cjelovite projekte, a **cjelovite primjere** za učenje i kao referencu.

## Ključne napomene

Ključne napomene o klijentima u ovom poglavlju su sljedeće:

- Mogu se koristiti za otkrivanje i pozivanje značajki na poslužitelju.
- Mogu pokrenuti poslužitelj dok se sami pokreću (kao u ovom poglavlju) no klijenti se mogu povezati i s već pokrenutim poslužiteljima.
- Odličan su način za isprobavanje mogućnosti poslužitelja uz alternative poput Inspectora, koji je opisan u prethodnom poglavlju.

## Provjerite svoje razumijevanje

Zašto treba navesti alate prije pozivanja jednog od njih? Popis klijentu govori koji su alati
dostupni i kakav ulaz svaki od njih očekuje.

## Dodatni resursi

- [Izrada klijenata u MCP-u](https://modelcontextprotocol.io/quickstart/client)

## Primjeri

- [Java kalkulator](../samples/java/calculator/README.md)
- [.NET kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript kalkulator](../samples/javascript/README.md)
- [TypeScript kalkulator](../samples/typescript/README.md)
- [Python kalkulator](../../../../03-GettingStarted/samples/python)
- [Rust kalkulator](../../../../03-GettingStarted/samples/rust)

## Što slijedi

- Sljedeće: [Izrada klijenta s LLM-om](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->