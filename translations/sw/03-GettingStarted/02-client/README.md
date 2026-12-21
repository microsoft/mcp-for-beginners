# Kuunda mteja

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo. **Makadirio ya muda:** Dakika 45–90, bila kujumuisha usanidi.
**Sharti la awali:** [Seva yako ya kwanza](../01-first-server/README.md).

**Mfululizo:** [Iliyotangulia: Seva ya kwanza](../01-first-server/README.md) |
[Inayofuata: Mteja mwenye LLM](../03-llm-client/README.md).

Wateja ni programu au hati maalum zinazowasiliana moja kwa moja na MCP Server ili kuomba rasilimali, zana na vidokezo. Tofauti na kutumia zana ya ukaguzi, ambayo hutoa kiolesura cha picha kwa ajili ya kuwasiliana na seva, kuandika mteja wako mwenyewe hukuruhusu kufanya mawasiliano kwa njia ya kiprogramu na kiotomatiki. Hii huwawezesha wasanidi programu kujumuisha uwezo wa MCP katika mitiririko yao ya kazi, kujiendeshea kazi na kujenga suluhisho maalum zinazokidhi mahitaji mahususi.

## Muhtasari

Somo hili linaanzisha dhana ya wateja ndani ya mfumo wa (MCP) . Utajifunza kuandika mteja wako mwenyewe na kuuunganisha na MCP Server.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kuelewa mambo ambayo mteja anaweza kufanya.
- Kuandika mteja wako mwenyewe.
- Kuunganisha na kujaribu mteja kwa MCP server ili kuhakikisha kuwa ya mwisho inafanya kazi inavyotarajiwa.

## Kuandika mteja kunahusisha nini?

Ili kuandika mteja, utahitaji kufanya yafuatayo:

- **Kuingiza maktaba zinazofaa**. Utatumia maktaba ileile kama hapo awali, lakini miundo tofauti.
- **Kuunda mfano wa mteja**. Hii itahusisha kuunda mfano wa mteja na kuuunganisha na njia ya usafirishaji iliyochaguliwa.
- **Kuamua ni rasilimali zipi zitakazoorodheshwa**. MCP server yako ina rasilimali, zana na vidokezo; unahitaji kuamua ni vipi utakavyoorodhesha.
- **Kuunganisha mteja na programu mwenyeji**. Ukishajua uwezo wa seva, unahitaji kuuunganisha na programu mwenyeji ili mtumiaji akiandika kidokezo au amri nyingine, kipengele husika cha seva kiitishwe.

Sasa kwa kuwa tunaelewa kwa ujumla tutakachofanya, tuangalie mfano unaofuata.

### Ni ombi gani huja kwanza?

Katika `2026-07-28` hakuna `initialize` salamu ya mkono wala simu ya kwanza inayohitajika.
Kila ombi hubeba toleo lake la itifaki na uwezo wa mteja katika `_meta`,
kwa hiyo maombi haya yote mawili yanaweza kuwa ya kwanza:

| Ombi la kwanza | Mteja anapolichagua | Seva hurudisha nini |
| --- | --- | --- |
| `server/discover` | Inataka matoleo yanayotumika na uwezo wa seva kabla ya kufanya jambo jingine. | `supportedVersions`, uwezo na taarifa za seva. |
| `tools/list` (au ombi jingine lolote la kawaida) | Tayari inajua toleo inalotaka. | Matokeo ya kawaida, au `-32022` yenye matoleo yanayotumika ikiwa toleo si sahihi. |

Seva LAZIMA itekeleze `server/discover`; wateja WANAWEZA kuiita. Mifano kadhaa ya
hapa chini hufanya ugunduzi kwanza; huo ni uamuzi wa wateja hao, si
kanuni ya itifaki. Hatua ya `first-request-without-discovery` katika
[nakala ya mawasiliano ya waya ya 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) inathibitisha kuwa mpangilio
mwingine hufanya kazi dhidi ya seva halisi.

Kwa mazoezi ya hiari kuhusu msimbo wa ndani na ruhusa za michakato, jaribu
[zoezi la kutafuta msimbo kwa kutumia stdio ya Python](./solution/python/code-lookup/README.md).
Linatumia hazina ya muda mfupi na halihitaji modeli wala akaunti ya wingu.

### Mfano wa mteja

Hebu tuangalie mfano huu wa mteja:

### TypeScript

Mteja huyu kamili huendeshwa kutoka `solution/typescript` baada ya `npm ci` na `npm run build`:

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

Mteja aliyejumuishwa kwenye hazina `for...in` mzunguko wake huchapisha faharasa za rasilimali, si majina ya rasilimali. Hauchapi faharasa zozote za rasilimali ikiwa seva haina rasilimali halisi za kuorodhesha; violezo huorodheshwa kando.
Hauchapi majina ya rasilimali. Hauchapi faharasa zozote za rasilimali seva isipokuwa
rasilimali; violezo huorodheshwa kando.

## Zoezi: Kuandika mteja

Kama ilivyosemwa hapo juu, tuchukue muda kueleza msimbo, na jisikie huru kuandika pamoja nasi ukipenda.
Chagua lugha moja. Vijisehemu vifuatavyo hujengwa kwa kutegemeana; kwa Python,
weka vijisehemu vya orodha na uitiwaji ndani ya `async with`
kizuizi kilichounganishwa, kabla hakijatoka. Suluhisho zilizounganishwa zina faili kamili.

### -1- Ingiza maktaba

Ingiza maktaba za mteja na usafirishaji. Kwa **stdio**, mteja huzindua
seva ya ndani na kubadilishana ujumbe kupitia ingizo na towe lake sanifu.
Kwa seva inayopangishwa kando, angalia
[HTTP Inayotiririka](../06-http-streaming/README.md). Usafirishaji wa zamani wa HTTP+SSE
umepitwa na wakati; usiutumie katika utekelezaji mpya.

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

Kwa Java, utaunda mteja unaounganishwa na MCP server kutoka zoezi lililotangulia. Kwa kutumia muundo uleule wa mradi wa Java Spring Boot kutoka [Kuanza na MCP Server](../../../../03-GettingStarted/01-first-server/solution/java), unda darasa jipya la Java linaloitwa `SDKClient` katika folda ya `src/main/java/com/microsoft/mcp/sample/client/` na uongeze maagizo yafuatayo ya uingizaji:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Utahitaji kuongeza vitegemezi vifuatavyo kwenye faili yako ya `Cargo.toml` .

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

Kuanzia hapo, unaweza kuingiza maktaba zinazohitajika katika msimbo wa mteja wako.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Sasa tuendelee na uundaji wa mfano.

### -2- Kuunda mfano wa mteja na usafirishaji

Tutahitaji kuunda mfano wa usafirishaji na mfano wa mteja wetu:

#### TypeScript

Weka toleo hilo mahususi wazi. `connect()` hufanya `server/discover`; seva isiyotoa toleo hili hushindwa badala ya kushusha toleo kimyakimya.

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

Katika mfano huu, `StdioServerParameters` hutambua mchakato wa seva.
`main` huunganisha mteja, hutuma ombi la ugunduzi, huthibitisha jibu,
na kutumia uwezo uliotangazwa na seva. Sehemu ya kuanzia huendeshwa `main`
kwa kutumia `asyncio.run`.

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeingiza maktaba zinazohitajika.
- Tumeunda usafirishaji wa stdio na mteja `mcpClient`. Mteja huyo tutamtumia kuorodhesha na kuita vipengele vya MCP Server.

Hoja hii inaelekeza kwenye DLL ya seva iliyokusanywa. Jenga
[mradi wa seva](./solution/server/README.md) ulio katika kiwango sawa kabla ya kuendesha mteja huyu.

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeunda mbinu kuu inayosanidi usafirishaji wa Streamable HTTP unaoelekeza kwenye `http://localhost:8080`; huwasiliana na sehemu-msingi chaguomsingi ya MCP ya seva, `/mcp`.
- Tumeunda darasa la mteja linalopokea usafirishaji kama kigezo cha kijenzi.
- Unda mteja sawia kutoka kwenye `io.modelcontextprotocol.modern` kifurushi cha SDK rasmi na ugundue `2026-07-28`.
- Tumia `HttpClientMcpTransport` kwa Streamable HTTP ya kila ombi, bila usanidi wa zamani au vipindi vya itifaki.

#### Rust

Mteja wa Rust aliyejumuishwa kwenye hazina huanzisha seva kutoka `03-GettingStarted/01-first-server/solution/rust`. Hutumia ugunduzi pamoja na `2026-07-28` kama toleo lake pekee linalopendelewa.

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

### -3- Kuorodhesha vipengele vya seva

Sasa tuna mteja anayeweza kuunganisha, programu inapoendeshwa. Hata hivyo, bado haorodheshi vipengele vyake, kwa hiyo tufanye hivyo sasa:

#### TypeScript

Kagua vipengele vilivyotangazwa na seva:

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

Hapa tunaorodhesha rasilimali zinazopatikana, `list_resources()` na zana, `list_tools` kisha tunazichapisha.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Huu ni mfano wa jinsi tunavyoweza kuorodhesha zana kwenye seva. Kwa kila zana, tunachapisha jina lake.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeita `client.tools().list()` ili kupata zana za seva.
- Tumepokea `ListToolsResult` yenye taarifa kuhusu zana zote, ikijumuisha majina, maelezo na miundo ya ingizo.

Itifaki haitambui tena `ping`. Unapohitaji kuangalia utumiaji wa toleo au uwezo, ita `server/discover`.

Sawa, sasa tumekusanya vipengele vyote. Sasa swali ni: tunavitumia lini? Mteja huyu ni rahisi sana; kwa maana kwamba tutahitaji kuita vipengele kwa uwazi tunapovitaka. Katika sura inayofuata, tutaunda mteja wa hali ya juu zaidi ambaye anaweza kutumia modeli yake kubwa ya lugha, yaani LLM. Kwa sasa, tuone jinsi tunavyoweza kuita vipengele kwenye seva:

#### Rust

Katika `main` kitendaji, baada ya kuunganisha mteja, soma taarifa za seva na uorodheshe baadhi ya vipengele vyake. Hakuna `initialize` salamu ya mkono; kila ombi hubeba metadata yake ya itifaki.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Kuita vipengele

Ili kuita vipengele, tunahitaji kuhakikisha kuwa tunabainisha hoja sahihi na, katika baadhi ya hali, jina la tunachojaribu kuita.

#### TypeScript

Soma salamu, pata kidokezo cha ukaguzi, na uite nyongeza:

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeita rasilimali inayoitwa `greeting` kwa kutumia `read_resource`.
- Tumeita zana inayoitwa `add` kwa kutumia `call_tool`.

#### .NET

1. Tuongeze msimbo wa kuita zana:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Ili kuchapisha matokeo, huu hapa msimbo wa kuyashughulikia:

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeita zana za kikokotoo kwa kutumia `client.tool(...).arguments(...).call()` builder ya SDK ya kisasa.
- Kila mwito wa zana hubainisha jina la zana na `Map` ya hoja zinazohitajika na zana hiyo.
- Zana za seva zinatarajia majina mahususi ya vigezo (kama vile "a", "b" kwa shughuli za hisabati).
- Matokeo hurejeshwa kama `CallToolResult` vitu vyenye jibu kutoka kwa seva.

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

### -5- Kuendesha mteja

Ili kuendesha mteja, andika amri ifuatayo kwenye terminal:

#### TypeScript

Kutoka `solution/typescript`, endesha:

```sh
npm ci
npm run build
npm run client
```

Mteja huanzisha `build/index.js` seva iliyo katika kiwango sawa; hakuna haja ya terminal tofauti ya seva.

#### Python

Kutoka `solution/python`, fuata
[maagizo ya usanidi](./solution/python/README.md), kisha endesha:

```sh
python client.py
```

#### .NET

Jenga [mradi wa seva](./solution/server/README.md), kisha endesha
mteja kutoka `solution/dotnet`:

```sh
dotnet run
```

#### Java

Kwanza, hakikisha MCP server yako inaendeshwa kwenye `http://localhost:8080`. Kisha endesha mteja:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Vinginevyo, unaweza kuendesha mradi kamili wa mteja uliotolewa kwenye folda ya suluhisho `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Kutoka `solution/rust`, fuata
[mwongozo wa usanidi wa Rust](./solution/rust/README.md), kisha endesha:

```bash
cargo fmt
cargo run
```

## Kazi ya kufanya

Katika kazi hii, utatumia yale uliyojifunza kuhusu kuunda mteja ili utengeneze mteja wako mwenyewe.

Hii hapa seva unayoweza kutumia na kuiita kupitia msimbo wa mteja wako. Angalia kama unaweza kuongeza vipengele zaidi kwenye seva ili kuifanya ivutie zaidi.

### TypeScript

Tumia seva hii ya sasa kwa kazi hiyo. Ongeza zana nyingine, kisha panua mteja aliyewekewa toleo mahususi ili aitie:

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

Angalia mifano rasmi ya kuongeza [vidokezo](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) na [rasilimali](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Pia, angalia kiungo hiki cha jinsi ya kuita [vidokezo na rasilimali](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Katika [sehemu iliyotangulia](../../../../03-GettingStarted/01-first-server), ulijifunza jinsi ya kuunda MCP server rahisi kwa Rust. Unaweza kuendelea kuiboresha au kuangalia kiungo hiki ili kupata mifano zaidi ya MCP server zinazotumia Rust: [Mifano ya MCP Server](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Suluhisho

Folda ya **suluhisho** ina wateja wa lugha mbalimbali. Baadhi yao huzindua seva ya
ndani, ilhali mteja wa Java huunganisha na seva inayoendeshwa kando.
Uwezo na usanidi hutofautiana; fuata README ya lugha yako.

### 📁 Muundo wa Suluhisho

Chagua lugha katika [orodha ya suluhisho](./solution/README.md). Kila suluhisho
lina faili zake za mradi na mwongozo wa usanidi. Saraka ya `solution/server` ina
seva ya ziada ya .NET.

### 🚀 Kila Suluhisho Lina Nini

Kila suluhisho la lugha mahususi linajumuisha mradi au hati pamoja na README
yenye maagizo ya usanidi na uendeshaji.

### 📖 Kutumia Suluhisho

Fuata README ya lugha uliyochagua ili kusakinisha vitegemezi, kujenga na kuendesha
mteja. **Matokeo ya mfano wa TypeScript** yanajumuisha kitu cha kidokezo na salamu
kiolezo, maandishi ya rasilimali na matokeo ya zana. Kwa mfano:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Kwa nyaraka kamili na maagizo ya hatua kwa hatua, tazama: **[📖 Nyaraka za Suluhisho](./solution/README.md)**

## 🎯 Mifano Kamili

Mifano hii inayojitegemea inaonyesha shughuli tofauti za mteja. Haitekelezi
vipengele vilevile vyote wala kutumia usafirishaji uleule.

### Mifano Kamili Inayopatikana

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Mteja wa Java anayetumia Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Mteja kamili wa C# anayetumia usafirishaji wa stdio na uanzishaji wa seva kiotomatiki |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Mteja wa TypeScript anayeonyesha zana, rasilimali na kidokezo |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Mteja wa Python wa async anayefuata vielekezi vya kurasa ili kuorodhesha kila zana inayopatikana |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Mteja wa sasa wa Rust anayetumia Tokio kwa shughuli za async |

**Kilichochukua nafasi yake:** Orodha rudufu ya Rust iliondolewa kwa sababu ilitumia
mzunguko wa maisha wa zamani na njia ya seva dada ambayo haipo. Tumia suluhisho la Rust linaloweza kuendeshwa
[Suluhisho la Rust](./solution/rust/README.md), linalochagua ugunduzi wa kisasa.
Tazama [rekodi ya mabadiliko ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
kuhusu mfumo wa kupeana mkono ulioondolewa.

### Jinsi ya Kuanza na Mifano Kamili

1. **Chagua lugha unayopendelea** kutoka kwenye jedwali lililo hapo juu
2. **Kagua faili kamili ya mfano** ili kuelewa utekelezaji mzima
3. **Endesha mfano** ukitumia [`complete_examples.md`](./complete_examples.md)
   au mwongozo wa suluhisho la Rust
4. **Rekebisha na kupanua** mfano kwa matumizi yako mahususi

Kwa nyaraka za kina kuhusu kuendesha na kubinafsisha mifano hii, tazama: **[📖 Nyaraka za Mifano Kamili](./complete_examples.md)**

### 💡 Suluhisho dhidi ya Mifano Kamili

| **Folda ya Suluhisho** | **Mifano Kamili** |
|--------------------|--------------------- |
| Muundo kamili wa mradi wenye faili za ujenzi | Utekelezaji katika faili moja |
| Tayari kuendeshwa pamoja na vitegemezi | Mifano ya msimbo inayolenga mada mahususi |
| Mradi mahususi wa lugha | Rejeleo la kujifunzia |
| Zana mahususi za lugha | Ulinganisho wa lugha mbalimbali |

Mbinu zote mbili zina manufaa - tumia **folda ya suluhisho** kwa miradi kamili na **mifano kamili** kwa ajili ya kujifunza na rejeleo.

## Mambo Muhimu ya Kukumbuka

Mambo muhimu ya kukumbuka kuhusu wateja katika sura hii ni haya:

- Inaweza kutumiwa kugundua na kuita vipengele kwenye seva.
- Inaweza kuanzisha seva wakati yenyewe inaanza (kama ilivyo katika sura hii) lakini wateja wanaweza pia kuunganishwa na seva ambazo tayari zinaendeshwa.
- Ni njia bora ya kujaribu uwezo wa seva pamoja na njia mbadala kama vile Inspector, kama ilivyoelezwa katika sura iliyotangulia.

## Pima uelewa wako

Kwa nini uorodheshe zana kabla ya kuita moja? Orodha humwambia mteja ni zana zipi
zinazopatikana na kila zana inahitaji ingizo gani.

## Nyenzo za Ziada

- [Kutengeneza wateja katika MCP](https://modelcontextprotocol.io/quickstart/client)

## Sampuli

- [Kikokotoo cha Java](../samples/java/calculator/README.md)
- [Kikokotoo cha .NET](../../../../03-GettingStarted/samples/csharp)
- [Kikokotoo cha JavaScript](../samples/javascript/README.md)
- [Kikokotoo cha TypeScript](../samples/typescript/README.md)
- [Kikokotoo cha Python](../../../../03-GettingStarted/samples/python)
- [Kikokotoo cha Rust](../../../../03-GettingStarted/samples/rust)

## Nini Kinachofuata

- Kinachofuata: [Kuunda mteja kwa kutumia LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->