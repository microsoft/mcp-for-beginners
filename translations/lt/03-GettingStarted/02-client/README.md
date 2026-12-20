# Kliento kūrimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems. **Planuojama trukmė:** 45–90 minučių, neįskaitant parengimo.
**Būtina sąlyga:** [Jūsų pirmasis serveris](../01-first-server/README.md).

**Mokymosi seka:** [Ankstesnė pamoka: pirmasis serveris](../01-first-server/README.md) |
[Kita pamoka: klientas su LLM](../03-llm-client/README.md).

Klientai – tai pasirinktinės programos arba scenarijai, tiesiogiai palaikantys ryšį su MCP serveriu, kad galėtų gauti išteklius, iškviesti įrankius ir naudoti raginimus. Skirtingai nei inspektoriaus įrankis, kuriame serveris valdomas naudojant grafinę sąsają, nuosavo kliento rašymas leidžia sąveikauti programiškai ir automatiškai. Taip kūrėjai gali integruoti MCP galimybes į savo darbo eigą, automatizuoti užduotis ir kurti konkretiems poreikiams pritaikytus sprendimus.

## Apžvalga

Šioje pamokoje pristatoma klientų sąvoka Model Context Protocol (MCP) ekosistemoje. Išmoksite parašyti nuosavą klientą ir prijungti jį prie MCP serverio.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Suprasti, ką gali atlikti klientas.
- Parašyti nuosavą klientą.
- Prijungti klientą prie MCP serverio ir jį išbandyti, kad įsitikintumėte, jog serveris veikia taip, kaip tikimasi.

## Ko reikia norint parašyti klientą?

Norėdami parašyti klientą, turėsite atlikti šiuos veiksmus:

- **Importuoti tinkamas bibliotekas**. Naudosite tą pačią biblioteką kaip ir anksčiau, tik kitas jos konstrukcijas.
- **Sukurti kliento egzempliorių**. Reikės sukurti kliento egzempliorių ir prijungti jį prie pasirinkto transporto metodo.
- **Nuspręsti, kuriuos išteklius išvardyti**. MCP serveris turi išteklių, įrankių ir raginimų; turite nuspręsti, kuriuos iš jų išvardyti.
- **Integruoti klientą į pagrindinę programą**. Sužinoję serverio galimybes, turite integruoti jį į pagrindinę programą, kad naudotojui įvedus raginimą ar kitą komandą būtų iškviesta atitinkama serverio funkcija.

Dabar, kai aukštu lygmeniu suprantame, ką ketiname daryti, pereikime prie pavyzdžio.

### Kuri užklausa siunčiama pirmiausia?

Pagal `2026-07-28` nėra `initialize` rankų paspaudimo ir nėra privalomo pirmojo iškvietimo.
Kiekvienoje užklausoje pateikiama protokolo versija ir kliento galimybės `_meta`,
todėl abi šios užklausos gali būti siunčiamos pirmiausia:

| Pirmoji užklausa | Kada klientas ją pasirenka | Ką grąžina serveris |
| --- | --- | --- |
| `server/discover` | Jis nori sužinoti palaikomas versijas ir serverio galimybes prieš atlikdamas bet kokį kitą veiksmą. | `supportedVersions`, galimybes ir serverio informaciją. |
| `tools/list` (arba bet kuri kita įprasta užklausa) | Jis jau žino norimą versiją. | Įprastas rezultatas arba `-32022` palaikomos versijos, jei versija netinkama. |

Serveriai PRIVALO įgyvendinti `server/discover`; klientai GALI jį iškviesti. Kai kurie iš
toliau pateiktų pavyzdžių pirmiausia atlieka aptikimą; tai tų klientų pasirinkimas, o ne
protokolo taisyklė. Veiksmas `first-request-without-discovery` žingsnis
[3.17 perdavimo sekoje](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) įrodo, kad
kita veiksmų tvarka veikia su tikru serveriu.

Jei norite pasirinktinai pasipraktikuoti su vietiniu kodu ir procesų teisėmis, išbandykite
[„Python“ stdio kodo paieškos užduotį](./solution/python/code-lookup/README.md).
Joje naudojama laikina saugykla; nereikia nei modelio, nei debesijos paskyros.

### Kliento pavyzdys

Peržiūrėkime šį kliento pavyzdį:

### TypeScript

Šis visas klientas paleidžiamas iš `solution/typescript` po `npm ci` ir `npm run build`:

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

Įtrauktas klientas `for...in` cikle pateikia išteklių indeksus, o ne išteklių
pavadinimus. Jei serveris nepateikia konkrečių išteklių, jis nepateikia ir jų indeksų; šablonai išvardijami atskirai.
šablonai išvardijami atskirai.

## Praktinė užduotis: kliento rašymas

Kaip minėta, išsamiai paaiškinkime kodą; jei norite, drąsiai rašykite jį kartu su mumis.
Pasirinkite vieną kalbą. Toliau pateikti fragmentai naudojami vienas po kito; jei renkatės „Python“,
įdėkite sąrašo ir iškvietimo fragmentus į prijungtą `async with`
bloką prieš jam baigiantis. Susietuose sprendimuose pateikti visi failai.

### -1- Bibliotekų importavimas

Importuokite kliento ir transporto bibliotekas. Naudojant **stdio**, klientas paleidžia
vietinį serverį ir keičiasi pranešimais per standartinius įvesties ir išvesties srautus.
Jei serveris talpinamas atskirai, žr.
[Streamable HTTP](../06-http-streaming/README.md). Senesnis HTTP+SSE
transportas yra nebenaudojamas; nenaudokite jo naujose realizacijose.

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

„Java“ sukursite klientą, kuris prisijungs prie ankstesnėje užduotyje sukurto MCP serverio. Naudodami tą pačią „Java Spring Boot“ projekto struktūrą kaip ir [Darbo su MCP serveriu pradžia](../../../../03-GettingStarted/01-first-server/solution/java), sukurkite naują „Java“ klasę, pavadintą `SDKClient` aplanke, ir pridėkite šiuos importus: `src/main/java/com/microsoft/mcp/sample/client/` aplanke ir pridėkite šiuos importus:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Turėsite pridėti šias priklausomybes į failą `Cargo.toml` .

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

Tada kliento kode galėsite importuoti reikiamas bibliotekas.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Toliau pereikime prie egzemplioriaus kūrimo.

### -2- Kliento ir transporto egzempliorių kūrimas

Turėsime sukurti transporto egzempliorių ir kliento egzempliorių:

#### TypeScript

Aiškiai nurodykite pataisos versiją. `connect()` atlieka `server/discover`; jei serveris šios versijos nepalaiko, procesas nutrūksta, o ne tyliai pereina prie senesnės versijos.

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

Šiame pavyzdyje `StdioServerParameters` nurodo serverio procesą.
`main` prijungia klientą, siunčia aptikimo užklausą, patikrina atsakymą
ir perima serverio nurodytas galimybes. Įvesties taškas paleidžiamas `main`
su `asyncio.run`.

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

Ankstesniame kode atlikome šiuos veiksmus:

- Importavome reikalingas bibliotekas.
- Sukūrėme stdio transportą ir klientą `mcpClient`. Klientą naudosime MCP serverio funkcijoms išvardyti ir iškviesti.

Argumentas nurodo sukompiliuotą serverio DLL failą. Prieš paleisdami šį klientą, sukurkite gretimą
[serverio projektą](./solution/server/README.md) .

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

Ankstesniame kode atlikome šiuos veiksmus:

- Sukūrėme pagrindinį metodą, kuris nustato „Streamable HTTP“ transportą ir nukreipia jį į `http://localhost:8080`; jis palaiko ryšį su numatytuoju serverio MCP galiniu tašku, `/mcp`.
- Sukūrėme kliento klasę, kurios konstruktoriaus parametras yra transportas.
- Sukurkite sinchroninį klientą iš oficialaus SDK paketo `io.modelcontextprotocol.modern` ir atlikite aptikimą `2026-07-28`.
- Naudokite `HttpClientMcpTransport` kiekvienai „Streamable HTTP“ užklausai, be pasenusio inicijavimo ar protokolo seansų.

#### Rust

Įtrauktas „Rust“ klientas paleidžia serverį iš `03-GettingStarted/01-first-server/solution/rust`. Jis atlieka aptikimą, o vienintelė pageidaujama versija yra `2026-07-28` .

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

### -3- Serverio funkcijų išvardijimas

Dabar turime klientą, kuris gali prisijungti, kai programa paleidžiama. Tačiau jis dar neišvardija serverio funkcijų, tad tai padarykime toliau:

#### TypeScript

Peržiūrėkite serverio nurodytas funkcijas:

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

Čia išvardijame pasiekiamus išteklius, `list_resources()` įrankius `list_tools` ir juos išvedame.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Aukščiau pateiktame pavyzdyje parodyta, kaip išvardyti serverio įrankius. Tada pateikiame kiekvieno įrankio pavadinimą.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Ankstesniame kode atlikome šiuos veiksmus:

- Iškvietėme `client.tools().list()` ir gavome serverio įrankius.
- Gavome `ListToolsResult` , kuriame pateikta informacija apie visus įrankius, įskaitant jų pavadinimus, aprašus ir įvesties schemas.

Protokole nebeapibrėžiamas `ping`. Jei reikia patikrinti palaikomas versijas arba galimybes, iškvieskite `server/discover`.

Puiku, dabar surinkome visas funkcijas. Kitas klausimas – kada jas naudoti? Šis klientas gana paprastas, nes norimas funkcijas turime iškviesti aiškiai. Kitame skyriuje sukursime sudėtingesnį klientą, kuris turės savo didelį kalbos modelį (LLM). O kol kas pažiūrėkime, kaip iškviesti serverio funkcijas:

#### Rust

Funkcijoje `main` , prijungę klientą, perskaitykite serverio informaciją ir išvardykite kai kurias jo funkcijas. Rankų paspaudimo nėra `initialize` ; kiekvienoje užklausoje pateikiami jai skirti protokolo metaduomenys.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Funkcijų iškvietimas

Norėdami iškviesti funkcijas, turime nurodyti tinkamus argumentus, o kai kuriais atvejais – ir iškviečiamos funkcijos pavadinimą.

#### TypeScript

Perskaitykite pasisveikinimą, gaukite peržiūros raginimą ir iškvieskite sudėties veiksmą:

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

Ankstesniame kode atlikome šiuos veiksmus:

- Iškvietėme išteklių, pavadintą `greeting` naudodami `read_resource`.
- Iškvietėme įrankį, pavadintą `add` naudodami `call_tool`.

#### .NET

1. Pridėkime kodą įrankiui iškviesti:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. O štai kodas, kuriuo galima pateikti rezultatą:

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

Ankstesniame kode atlikome šiuos veiksmus:

- Iškvietėme skaičiuotuvo įrankius naudodami šiuolaikinio SDK `client.tool(...).arguments(...).call()` kūrimo priemonę.
- Kiekviename įrankio iškvietime nurodomas įrankio pavadinimas ir `Map` argumentų rinkinys, kurio reikia tam įrankiui.
- Serverio įrankiams reikia konkrečių parametrų pavadinimų (pavyzdžiui, „a“ ir „b“ atliekant matematinius veiksmus).
- Rezultatai grąžinami kaip `CallToolResult` objektai, kuriuose pateikiamas serverio atsakymas.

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

### -5- Kliento paleidimas

Norėdami paleisti klientą, terminale įveskite šią komandą:

#### TypeScript

Iš `solution/typescript`paleiskite:

```sh
npm ci
npm run build
npm run client
```

Klientas paleidžia gretimą `build/index.js` serverį; atskiro serverio terminalo nereikia.

#### Python

Iš `solution/python`vadovaukitės jo
[sąrankos instrukcijomis](./solution/python/README.md), tada paleiskite:

```sh
python client.py
```

#### .NET

Sukurkite gretimą [serverio projektą](./solution/server/README.md), tada paleiskite
klientą iš `solution/dotnet`:

```sh
dotnet run
```

#### Java

Pirmiausia įsitikinkite, kad MCP serveris veikia adresu `http://localhost:8080`. Tada paleiskite klientą:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Taip pat galite paleisti visą kliento projektą, pateiktą sprendimų aplanke `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Iš `solution/rust`vadovaukitės
[„Rust“ sąrankos vadovu](./solution/rust/README.md), tada paleiskite:

```bash
cargo fmt
cargo run
```

## Užduotis

Šioje užduotyje pritaikysite tai, ką išmokote kurdami klientą, ir sukursite nuosavą klientą.

Galite naudoti šį serverį, į kurį reikės kreiptis kliento kodu. Pažiūrėkite, ar pavyks į serverį įtraukti daugiau funkcijų, kad jis būtų įdomesnis.

### TypeScript

Šiai užduočiai naudokite esamą serverį. Pridėkite kitą įrankį, tada išplėskite versiją fiksuojantį klientą, kad jis galėtų jį iškviesti:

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

Kaip pridėti [raginimų](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) ir [išteklių](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Taip pat peržiūrėkite šią nuorodą ir sužinokite, kaip iškviesti [raginimus ir išteklius](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Ankstesniame [skyriuje](../../../../03-GettingStarted/01-first-server)išmokote sukurti paprastą MCP serverį su „Rust“. Galite tęsti jį kurti arba peržiūrėti šią nuorodą, kurioje pateikta daugiau „Rust“ pagrįstų MCP serverių pavyzdžių: [MCP serverių pavyzdžiai](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Sprendimas

Aplanke **„solution“** pateikiami konkrečioms kalboms skirti klientai. Kai kurie paleidžia
vietinį serverį, o „Java“ klientas prisijungia prie atskirai veikiančio serverio.
Galimybės ir sąranka skiriasi; vadovaukitės savo kalbos README failu.

### 📁 Sprendimo struktūra

Pasirinkite kalbą [sprendimų rodyklėje](./solution/README.md). Kiekviename sprendime
yra atskiri projekto failai ir sąrankos vadovas. Aplanke `solution/server` yra papildomas .NET serveris.
yra papildomas .NET serveris.

### 🚀 Kas įtraukta į kiekvieną sprendimą

Kiekviename konkrečiai kalbai skirtame sprendime yra projektas arba scenarijus ir README failas
su sąrankos ir paleidimo instrukcijomis.

### 📖 Kaip naudoti sprendimus

Vadovaukitės pasirinktos kalbos README failu: įdiekite priklausomybes, sukurkite ir paleiskite
klientą. **„TypeScript“ pavyzdžio išvestyje** pateikiamas raginimo objektas ir pasisveikinimas
šabloną, išteklių tekstą ir įrankio rezultatą. Pavyzdžiui:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Išsamią dokumentaciją ir nuoseklias instrukcijas rasite čia: **[📖 Sprendimo dokumentacija](./solution/README.md)**

## 🎯 Išsamūs pavyzdžiai

Šie savarankiški pavyzdžiai iliustruoja skirtingas klientų operacijas. Jie ne
visi įgyvendina tas pačias funkcijas ir naudoja tą patį transportą.

### Galimi išsamūs pavyzdžiai

| Kalba | Failas | Aprašymas |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java klientas, naudojantis Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Išsamus C# klientas, naudojantis stdio transportą ir automatiškai paleidžiantis serverį |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript klientas, demonstruojantis įrankius, išteklių ir užklausą |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asinchroninis Python klientas, sekantis puslapių numeravimo žymeklius, kad išvardytų visus galimus įrankius |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Naujausias Rust klientas, asinchroninėms operacijoms naudojantis Tokio |

**Kas tai pakeitė:** Pasikartojantis Rust įrašas pašalintas, nes jame naudotas
pasenęs gyvavimo ciklas ir neegzistuojantis gretimo serverio kelias. Naudokite veikiantį
[Rust sprendimą](./solution/rust/README.md), kuriame pasirenkamas šiuolaikinis aptikimo būdas.
Žr. [2026-07-28 pakeitimų žurnalą](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ir informaciją apie pašalintą ryšio inicijavimo procedūrą.

### Darbo su išsamiais pavyzdžiais pradžia

1. **Pasirinkite pageidaujamą kalbą** iš pirmiau pateiktos lentelės
2. **Peržiūrėkite visą pavyzdžio failą** kad suprastumėte visą įgyvendinimą
3. **Paleiskite pavyzdį** naudodami [`complete_examples.md`](./complete_examples.md)
   arba Rust sprendimo vadovą
4. **Pakeiskite ir išplėskite** pavyzdį pagal savo konkretų naudojimo atvejį

Išsamią informaciją apie šių pavyzdžių paleidimą ir tinkinimą rasite čia: **[📖 Išsamių pavyzdžių dokumentacija](./complete_examples.md)**

### 💡 Sprendimas ir išsamūs pavyzdžiai

| **Sprendimo aplankas** | **Išsamūs pavyzdžiai** |
|--------------------|--------------------- |
| Visa projekto struktūra su komponavimo failais | Vieno failo realizacijos |
| Paruošta paleisti su priklausomybėmis | Tiksliniai kodo pavyzdžiai |
| Konkrečiai kalbai skirtas projektas | Mokomoji medžiaga |
| Konkrečiai kalbai skirti įrankiai | Įvairių kalbų palyginimas |

Abu būdai naudingi – naudokite **sprendimo aplanką** visiems projektams, o **išsamius pavyzdžius** mokymuisi ir kaip informacinę medžiagą.

## Svarbiausios mintys

Šiame skyriuje apie klientus svarbiausia štai kas:

- Galima naudoti serverio funkcijoms aptikti ir iškviesti.
- Gali paleisti serverį kartu su pačiu klientu (kaip šiame skyriuje) tačiau klientai taip pat gali prisijungti prie jau veikiančių serverių.
- Tai puikus būdas išbandyti serverio galimybes ir palyginti jas su alternatyvomis, pavyzdžiui, Inspector, kuris buvo aptartas ankstesniame skyriuje.

## Pasitikrinkite, ar supratote

Kodėl prieš iškviečiant įrankį reikia išvardyti įrankius? Sąrašas nurodo klientui, kokie įrankiai
prieinami ir kokių įvesties duomenų reikia kiekvienam įrankiui.

## Papildomi ištekliai

- [Klientų kūrimas naudojant MCP](https://modelcontextprotocol.io/quickstart/client)

## Pavyzdžiai

- [Java skaičiuotuvas](../samples/java/calculator/README.md)
- [.NET skaičiuotuvas](../../../../03-GettingStarted/samples/csharp)
- [JavaScript skaičiuotuvas](../samples/javascript/README.md)
- [TypeScript skaičiuotuvas](../samples/typescript/README.md)
- [Python skaičiuotuvas](../../../../03-GettingStarted/samples/python)
- [Rust skaičiuotuvas](../../../../03-GettingStarted/samples/rust)

## Kas toliau

- Toliau: [Kliento kūrimas naudojant LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->