# Kliens létrehozása

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő. **Becsült idő:** 45–90 perc, a beállítás nélkül.
**Előfeltétel:** [Az első szervered](../01-first-server/README.md).

**Tanulási útvonal:** [Előző: Első szerver](../01-first-server/README.md) |
[Következő: Kliens LLM-mel](../03-llm-client/README.md).

A kliensek olyan egyéni alkalmazások vagy szkriptek, amelyek közvetlenül kommunikálnak egy MCP-kiszolgálóval erőforrások, eszközök és promptok lekéréséhez. Az inspector eszközzel ellentétben, amely grafikus felületet biztosít a kiszolgálóval való interakcióhoz, saját kliens írásával programozott és automatizált módon kommunikálhatunk. Ez lehetővé teszi a fejlesztők számára, hogy az MCP képességeit saját munkafolyamataikba integrálják, automatizálják a feladatokat, és az igényeikre szabott megoldásokat készítsenek.

## Áttekintés

Ez a lecke bemutatja a kliensek fogalmát a Model Context Protocol (MCP) ökoszisztémájában. Megtanulod, hogyan írj saját klienst, és hogyan csatlakoztasd egy MCP-kiszolgálóhoz.

## Tanulási célok

A lecke végére képes leszel:

- Megérteni, mire képes egy kliens.
- Saját klienst írni.
- Csatlakoztatni és tesztelni a klienst egy MCP-kiszolgálóval, hogy megbizonyosodj arról, hogy az utóbbi az elvárásoknak megfelelően működik.

## Mi kell egy kliens megírásához?

A kliens megírásához a következőkre lesz szükséged:

- **A megfelelő könyvtárak importálása**. Ugyanazt a könyvtárat fogod használni, mint korábban, csak más konstrukciókat.
- **Kliens létrehozása**. Ehhez létre kell hozni a kliens egy példányát, és csatlakoztatni kell a kiválasztott átviteli módhoz.
- **A felsorolandó erőforrások kiválasztása**. Az MCP-kiszolgálód erőforrásokat, eszközöket és promptokat tartalmaz; el kell döntened, melyeket listázza.
- **A kliens integrálása egy gazdaalkalmazásba**. Miután megismerted a kiszolgáló képességeit, integrálnod kell azokat a gazdaalkalmazásodba, hogy amikor a felhasználó promptot vagy más parancsot ír be, a megfelelő kiszolgálófunkció meghívódjon.

Most, hogy nagy vonalakban értjük, mit fogunk csinálni, nézzünk meg egy példát.

### Melyik kérés érkezik először?

A(z) `2026-07-28` nincs `initialize` kézfogás, és nincs kötelező első hívás.
Minden kérés tartalmazza a protokoll verzióját és az ügyfél képességeit a(z) `_meta`,
mezőben, ezért mindkettő érvényes első kérés:

| Első kérés | Amikor a kliens ezt választja | A kiszolgáló válasza |
| --- | --- | --- |
| `server/discover` | Mielőtt bármi mást tenne, le szeretné kérni a támogatott verziókat és a kiszolgáló képességeit. | `supportedVersions`, képességeket és kiszolgálóinformációkat. |
| `tools/list` (vagy bármely más szokásos kérés) | Már tudja, melyik verziót szeretné használni. | A szokásos eredmény, vagy `-32022` a támogatott verziókkal, ha a verzió nem megfelelő. |

A kiszolgálóknak KÖTELEZŐ megvalósítaniuk a(z) `server/discover`módszert; a kliensek MEGHÍVHATJÁK. Az alábbi példák közül több először felderítést végez; ez az adott kliensek választása, nem
protokollszabály. A(z)
protokollszabály. A(z) `first-request-without-discovery` lépés a(z)
[3.17-es protokoll-átiratban](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) bizonyítja, hogy a(z)
másik sorrend is működik egy valódi kiszolgálóval.

Ha helyi kóddal és folyamatengedélyekkel szeretnél gyakorolni, próbáld ki a(z)
[Python stdio kódkereső gyakorlatot](./solution/python/code-lookup/README.md).
Egy eldobható adattárat használ, és nincs szükség hozzá modellre vagy felhőfiókra.

### Példakliens

Nézzük meg ezt a példaklienst:

### TypeScript

Ez a teljes kliens innen fut: `solution/typescript` után `npm ci` és `npm run build`:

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

A tárolt kliens `for...in` ciklusa erőforrás-indexeket ír ki, nem erőforrásneveket. Ha a kiszolgáló nem sorol fel konkrét
erőforrásokat, nem jelenít meg erőforrás-indexeket; a sablonokat külön sorolja fel.
A sablonokat külön sorolja fel.

## Gyakorlat: Kliens írása

Ahogy fentebb is említettük, szánjunk időt a kód magyarázatára, és nyugodtan kódolj velünk, ha szeretnél.
Válassz egy nyelvet. Az alábbi kódrészletek egymásra épülnek; Python esetén
illeszd be a listázó és meghívó kódrészleteket a csatlakoztatott `async with`
blokkba, mielőtt az kilép. A hivatkozott megoldások teljes fájlokat tartalmaznak.

### -1- Könyvtárak importálása

Importáld a kliens- és átviteli könyvtárakat. A(z) **stdio**, esetén a kliens elindít egy
helyi kiszolgálót, és a standard bemeneten, illetve kimeneten keresztül vált üzeneteket vele.
Külön üzemeltetett kiszolgáló esetén lásd a(z)
[Streamable HTTP-t](../06-http-streaming/README.md). A régebbi HTTP+SSE
átviteli mód elavult; ne használd új megvalósításokhoz.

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

Java esetén olyan klienst hozunk létre, amely csatlakozik az előző gyakorlat MCP-kiszolgálójához. Használd ugyanazt a Java Spring Boot projektstruktúrát, amelyet a(z) [Ismerkedés az MCP-kiszolgálóval](../../../../03-GettingStarted/01-first-server/solution/java)útmutatóban, hozz létre egy új Java-osztályt, amelynek neve `SDKClient` a(z) `src/main/java/com/microsoft/mcp/sample/client/` mappában legyen, majd add hozzá a következő importokat:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

A következő függőségeket kell hozzáadnod a(z) `Cargo.toml` fájlhoz.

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

Ezután importálhatod a szükséges könyvtárakat a klienskódba.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Lépjünk tovább a példányosításra.

### -2- A kliens és az átviteli mód példányosítása

Létre kell hoznunk egy példányt az átviteli módból és a kliensből:

#### TypeScript

Rögzítsd kifejezetten a verziót. `connect()` végrehajtja a(z) `server/discover`műveletet; ha a kiszolgáló nem támogatja ezt a verziót, a folyamat csendes visszaminősítés helyett hibával leáll.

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

Ebben a példában a(z) `StdioServerParameters` azonosítja a kiszolgálófolyamatot.
`main` csatlakoztatja a klienst, felderítési kérést küld, ellenőrzi a választ,
majd átveszi a kiszolgáló által közzétett képességeket. A belépési pont a(z) `main`
segítségével fut `asyncio.run`.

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

A fenti kódban a következőket végeztük el:

- Importáltuk a szükséges könyvtárakat.
- Létrehoztunk egy stdio átviteli módot és egy klienst `mcpClient`. Ez utóbbit fogjuk használni az MCP-kiszolgáló funkcióinak listázására és meghívására.

Az argumentum egy lefordított kiszolgáló-DLL-re mutat. Építsd le a testvér
[kiszolgálóprojektet](./solution/server/README.md) a kliens futtatása előtt.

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

A fenti kódban a következőket végeztük el:

- Létrehoztunk egy main metódust, amely Streamable HTTP átviteli módot állít be, és a következőre mutat: `http://localhost:8080`. Ez a kiszolgáló alapértelmezett MCP-végpontjával kommunikál, `/mcp`.
- Létrehoztunk egy kliensosztályt, amely konstruktorparaméterként kapja meg az átviteli módot.
- Létrehoztunk egy szinkron klienst a hivatalos SDK `io.modelcontextprotocol.modern` csomagjából, és felderítettük a(z) `2026-07-28`.
- Használd a(z) `HttpClientMcpTransport` csomagot kérésenkénti Streamable HTTP-hez, régi inicializálás vagy protokollmunkamenetek nélkül.

#### Rust

A tárolt Rust-kliens a(z) `03-GettingStarted/01-first-server/solution/rust`helyről indítja a kiszolgálót. Felderítést végez a(z) `2026-07-28` használatával, amely az egyetlen előnyben részesített verziója.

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

### -3- A kiszolgáló funkcióinak listázása

Most már van egy kliensünk, amely csatlakozni tud a program futtatásakor. A funkcióit azonban még nem listázza, ezért ezt fogjuk most megtenni:

#### TypeScript

Vizsgáld meg a kiszolgáló által közzétett funkciókat:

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

Itt listázzuk az elérhető erőforrásokat, `list_resources()` valamint az eszközöket, `list_tools` és kiírjuk őket.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

A fenti példa megmutatja, hogyan listázhatjuk a kiszolgáló eszközeit. Ezután kiírjuk mindegyik eszköz nevét.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

A fenti kódban a következőket végeztük el:

- Meghívtuk a(z) `client.tools().list()` függvényt a kiszolgáló eszközeinek lekéréséhez.
- Kaptunk egy `ListToolsResult` objektumot, amely az összes eszköz adatait tartalmazza, beleértve a nevüket, leírásukat és bemeneti sémáikat.

A protokoll már nem határozza meg a(z) `ping`módszert. Ha a verziótámogatást vagy a képességeket kell ellenőrizned, hívd meg a(z) `server/discover`.

Nagyszerű, most már összegyűjtöttük az összes funkciót. De mikor használjuk őket? Ez a kliens meglehetősen egyszerű: kifejezetten meg kell hívnunk a funkciókat, amikor használni akarjuk őket. A következő fejezetben egy fejlettebb klienst készítünk, amely saját nagy nyelvi modellhez, azaz LLM-hez fér hozzá. Egyelőre nézzük meg, hogyan hívhatjuk meg a kiszolgáló funkcióit:

#### Rust

A(z) `main` függvényben, miután csatlakoztattad a klienst, olvasd be a kiszolgáló adatait, és listázz néhány funkciót. Nincs `initialize` kézfogás; minden kérés saját protokoll-metaadatokat tartalmaz.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Funkciók meghívása

A funkciók meghívásához meg kell adnunk a megfelelő argumentumokat, és bizonyos esetekben a meghívni kívánt funkció nevét is.

#### TypeScript

Olvasd be az üdvözlést, kérd le az értékelési promptot, és hívd meg az összeadást:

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

A fenti kódban a következőket végeztük el:

- Meghívtunk egy nevű erőforrást: `greeting` a(z) `read_resource`.
- Meghívtunk egy nevű eszközt: `add` a(z) `call_tool`.

#### .NET

1. Adjunk hozzá néhány kódsort egy eszköz meghívásához:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Az eredmény kiírásához a következő kód kezeli azt:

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

A fenti kódban a következőket végeztük el:

- Számológépes eszközöket hívtunk meg a modern SDK `client.tool(...).arguments(...).call()` építőjével.
- Minden eszközhívás tartalmazza az eszköz nevét és a szükséges `Map` argumentumok
- térképét. (A kiszolgáló eszközei meghatározott paraméterneveket várnak,).
- például matematikai műveleteknél az „a” és „b” nevet. `CallToolResult` Az eredményeket a kiszolgáló válaszát tartalmazó

#### objektumok adják vissza.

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

### -5- A kliens futtatása

A kliens futtatásához írd be a következő parancsot a terminálba:

#### TypeScript

A(z) `solution/typescript`könyvtárból futtasd:

```sh
npm ci
npm run build
npm run client
```

A kliens elindítja a testvér `build/index.js` kiszolgálót; nincs szükség külön kiszolgálóterminálra.

#### Python

A(z) `solution/python`könyvtárból kövesd a(z)
[beállítási útmutatót](./solution/python/README.md), majd futtasd:

```sh
python client.py
```

#### .NET

Építsd le a testvér [kiszolgálóprojektet](./solution/server/README.md), majd futtasd
a klienst innen: `solution/dotnet`:

```sh
dotnet run
```

#### Java

Először győződj meg arról, hogy az MCP-kiszolgáló fut a következő címen: `http://localhost:8080`. Ezután futtasd a klienst:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Másik lehetőségként futtathatod a megoldás mappájában található teljes kliensprojektet is. `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

A(z) `solution/rust`könyvtárból kövesd a(z)
[Rust beállítási útmutatót](./solution/rust/README.md), majd futtasd:

```bash
cargo fmt
cargo run
```

## Feladat

Ebben a feladatban a kliens készítése során tanultakat alkalmazva saját klienst fogsz létrehozni.

Használhatod ezt a kiszolgálót, amelyet a klienskódon keresztül kell meghívnod. Próbálj meg további funkciókat hozzáadni, hogy érdekesebbé tedd.

### TypeScript

A feladathoz használd ezt a meglévő kiszolgálót. Adj hozzá egy újabb eszközt, majd bővítsd a rögzített klienst, hogy meghívja azt:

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

A hivatalos példákban megtalálod, hogyan adhatsz hozzá [promptokat](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) és [erőforrásokat](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Nézd meg ezt a hivatkozást is, amely bemutatja, hogyan hívhatók meg a(z) [promptok és erőforrások](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Az [előző szakaszban](../../../../03-GettingStarted/01-first-server)megtanultad, hogyan hozhatsz létre egyszerű MCP-kiszolgálót Rust nyelven. Folytathatod annak fejlesztését, vagy további Rust-alapú MCP-kiszolgálópéldákért megnézheted ezt a hivatkozást: [MCP-kiszolgálópéldák](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Megoldás

A **megoldás mappája** nyelvenkénti klienseket tartalmaz. Néhány kliens elindít egy
helyi kiszolgálót, míg a Java-kliens egy külön futó kiszolgálóhoz csatlakozik.
A képességek és a beállítások nyelvenként eltérnek; kövesd a nyelvedhez tartozó README útmutatását.

### 📁 A megoldások felépítése

Válassz nyelvet a(z) [megoldások jegyzékében](./solution/README.md). Minden megoldás
saját projektfájlokkal és beállítási útmutatóval rendelkezik. A(z) `solution/server` könyvtár
egy további .NET-kiszolgálót tartalmaz.

### 🚀 Mit tartalmaznak a megoldások?

Minden nyelvspecifikus megoldás tartalmaz egy projektet vagy szkriptet, valamint egy README-fájlt
a beállítási és futtatási útmutatóval.

### 📖 A megoldások használata

A függőségek telepítéséhez, a projekt lefordításához és futtatásához kövesd
a kiválasztott nyelv README-fájlját. **Példa a TypeScript kimenetére** egy promptobjektumot és egy üdvözlést tartalmaz
sablon, az erőforrás szövege és egy eszköz eredménye. Például:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

A teljes dokumentációért és a lépésről lépésre szóló útmutatóért lásd: **[📖 Megoldásdokumentáció](./solution/README.md)**

## 🎯 Teljes példák

Ezek az önálló példák különböző kliensműveleteket mutatnak be. Nem
mindegyik valósítja meg ugyanazokat a funkciókat, vagy használja ugyanazt az átviteli módot.

### Elérhető teljes példák

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java-kliens Streamable HTTP használatával |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Teljes C# kliens, amely stdio átviteli módot használ automatikus szerverindítással |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript-kliens, amely eszközöket, erőforrást és promptot mutat be |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Aszinkron Python-kliens, amely lapozási kurzorok használatával listázza az összes elérhető eszközt |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Aktuális Rust-kliens, amely a Tokio-t használja aszinkron műveletekhez |

**Mi váltotta fel:** A duplikált Rust-bejegyzést eltávolítottuk, mert a régi életciklust használta,
és egy nem létező testvérszerver-útvonalra hivatkozott. Használd a futtatható
[Rust-megoldást](./solution/rust/README.md), amely a modern felderítést választja.
Lásd a [2026. 07. 28-i változásnaplót](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
az eltávolított kézfogásról.

### Első lépések a teljes példákkal

1. **Válaszd ki a kívánt programozási nyelvet** a fenti táblázatból
2. **Tekintsd át a teljes példafájlt** a teljes megvalósítás megértéséhez
3. **Futtasd a példát** a következővel: [`complete_examples.md`](./complete_examples.md)
   vagy a Rust-megoldás útmutatóját
4. **Módosítsd és bővítsd** a példát az adott felhasználási esetedhez

Az alábbiakban részletes dokumentációt találsz a példák futtatásáról és testreszabásáról: **[📖 A teljes példák dokumentációja](./complete_examples.md)**

### 💡 Megoldás vagy teljes példa

| **Megoldásmappa** | **Teljes példák** |
|--------------------|--------------------- |
| Teljes projektstruktúra buildfájlokkal | Egyfájlos megvalósítások |
| Függőségekkel együtt azonnal futtatható | A lényegre összpontosító kódpéldák |
| Programozási nyelvspecifikus projekt | Oktatási célú referencia |
| Programozási nyelvspecifikus eszközök | Nyelvek közötti összehasonlítás |

Mindkét megközelítés hasznos – használd a **megoldásmappát** teljes projektekhez, a **teljes példákat** pedig tanuláshoz és referenciaként.

## Legfontosabb tudnivalók

A fejezet legfontosabb, kliensekkel kapcsolatos tanulságai:

- A szerver funkcióinak felderítésére és meghívására egyaránt használhatók.
- Elindíthatnak egy szervert, miközben ők maguk is elindulnak (ahogy ebben a fejezetben) de a kliensek futó szerverekhez is csatlakozhatnak.
- Remek lehetőséget nyújt a szerver képességeinek kipróbálására, az előző fejezetben bemutatott Inspectorhoz hasonló alternatívák mellett.

## Ellenőrizd a tudásodat

Miért kell listázni az eszközöket, mielőtt meghívnánk egyet? A lista megmutatja a kliensnek, mely eszközök
érhetők el, és milyen bemenetet vár mindegyik.

## További források

- [Kliensek készítése MCP-ben](https://modelcontextprotocol.io/quickstart/client)

## Minták

- [Java-számológép](../samples/java/calculator/README.md)
- [.NET-számológép](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-számológép](../samples/javascript/README.md)
- [TypeScript-számológép](../samples/typescript/README.md)
- [Python-számológép](../../../../03-GettingStarted/samples/python)
- [Rust-számológép](../../../../03-GettingStarted/samples/rust)

## Mi következik

- Következő: [Kliens létrehozása LLM-mel](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->