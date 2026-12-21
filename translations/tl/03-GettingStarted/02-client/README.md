# Paggawa ng client

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan. **Tinatayang tagal:** 45–90 minuto, hindi kasama ang paghahanda.
**Kinakailangan:** [Ang una mong server](../01-first-server/README.md).

**Paglalakbay:** [Nakaraan: Unang server](../01-first-server/README.md) |
[Susunod: Client na may LLM](../03-llm-client/README.md).

Mga custom na application o script ang mga client na direktang nakikipag-ugnayan sa MCP Server upang humiling ng mga resource, tool, at prompt. Hindi tulad ng paggamit sa inspector tool, na nagbibigay ng graphical interface para makipag-ugnayan sa server, kapag sarili mong client ang isinulat mo, nagiging posible ang mga programatiko at awtomatikong pakikipag-ugnayan. Nagbibigay-daan ito sa mga developer na isama ang mga kakayahan ng MCP sa sarili nilang mga workflow, i-automate ang mga gawain, at bumuo ng mga custom na solusyong iniakma sa mga partikular na pangangailangan.

## Pangkalahatang-ideya

Ipinapakilala sa araling ito ang konsepto ng mga client sa loob ng ecosystem ng Model Context Protocol (MCP) . Matututuhan mong magsulat ng sarili mong client at ikonekta ito sa isang MCP Server.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Maunawaan kung ano ang magagawa ng isang client.
- Magsulat ng sarili mong client.
- Ikonekta at subukan ang client sa isang MCP server upang matiyak na gumagana ito ayon sa inaasahan.

## Ano ang kailangan sa pagsulat ng client?

Para magsulat ng client, kailangan mong gawin ang sumusunod:

- **I-import ang mga tamang library**. Gagamitin mo ang parehong library gaya ng dati, pero ibang mga construct.
- **Gumawa ng instance ng client**. Kabilang dito ang paggawa ng instance ng client at pagkonekta nito sa napiling paraan ng transportasyon.
- **Magpasya kung aling mga resource ang ililista**. May mga resource, tool, at prompt ang MCP server mo; kailangan mong magpasya kung alin sa mga ito ang ililista.
- **Isama ang client sa isang host application**. Kapag alam mo na ang mga kakayahan ng server, kailangan mo itong isama sa host application mo upang matawag ang kaukulang feature ng server kapag nag-type ang user ng prompt o ibang utos.

Ngayong nauunawaan na natin sa pangkalahatan ang gagawin natin, tingnan naman natin ang isang halimbawa.

### Aling request ang unang ipinapadala?

Sa `2026-07-28` walang `initialize` handshake at walang kinakailangang unang tawag.
Nakalakip sa bawat request ang bersyon ng protocol nito at mga kakayahan ng client sa `_meta`,
kaya parehong wastong unang request ang mga ito:

| Unang request | Kapag pinili ito ng client | Ibinabalik ng server |
| --- | --- | --- |
| `server/discover` | Gusto muna nitong malaman ang mga sinusuportahang bersyon at kakayahan ng server bago gumawa ng anupaman. | `supportedVersions`, mga kakayahan at impormasyon ng server. |
| `tools/list` (o anumang iba pang karaniwang request) | Alam na nito ang bersyong gusto nito. | Ang karaniwang resulta, o `-32022` na may mga sinusuportahang bersyon kung mali ang bersyon. |

DAPAT ipatupad ng mga server ang `server/discover`; MAAARI itong tawagin ng mga client. Nagsasagawa muna ng discovery ang ilan sa mga
halimbawa sa ibaba; pagpili ito ng mga client na iyon, hindi isang
tuntunin ng protocol. Pinatutunayan ng hakbang na `first-request-without-discovery` sa
[3.17 wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) na gumagana ang
ibang pagkakasunod-sunod sa isang totoong server.

Para sa opsyonal na pagsasanay gamit ang lokal na code at mga pahintulot sa proseso, subukan ang
[Python stdio code-lookup exercise](./solution/python/code-lookup/README.md).
Gumagamit ito ng pansamantalang repository at hindi nangangailangan ng model o cloud account.

### Halimbawang client

Tingnan natin ang halimbawang client na ito:

### TypeScript

Tumatakbo ang kumpletong client na ito mula sa `solution/typescript` pagkatapos ng `npm ci` at `npm run build`:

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

Ang `for...in` loop ng client na kasama sa repository ay nagpi-print ng mga index ng resource, hindi ng mga pangalan ng resource
Hindi ito nagpi-print ng mga index ng resource kapag walang aktuwal na resource sa listahan ng server; hiwalay na nakalista ang mga template.
; hiwalay na nakalista ang mga template.

## Ehersisyo: Pagsulat ng client

Gaya ng nabanggit sa itaas, maglalaan tayo ng oras para ipaliwanag ang code. Maaari ka ring sabay na mag-code kung gusto mo.
Pumili ng isang wika. Magkakaugnay ang mga sumusunod na snippet; para sa Python,
ilagay ang mga snippet para sa paglilista at pagtawag sa loob ng nakakonektang `async with`
block, bago ito matapos. May kumpletong file sa mga naka-link na solusyon.

### -1- I-import ang mga library

I-import ang mga library para sa client at transportasyon. Sa **stdio**, naglulunsad ang client ng
lokal na server at nagpapalitan ng mga mensahe gamit ang standard input at output nito.
Para sa server na naka-host nang hiwalay, tingnan ang
[Streamable HTTP](../06-http-streaming/README.md). Hindi na ginagamit ang mas lumang HTTP+SSE
transport; huwag itong gamitin sa mga bagong implementasyon.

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

Para sa Java, gagawa ka ng client na kumokonekta sa MCP server mula sa naunang ehersisyo. Gamit ang parehong istruktura ng Java Spring Boot project mula sa [Pagsisimula sa MCP Server](../../../../03-GettingStarted/01-first-server/solution/java), gumawa ng bagong Java class na tinatawag na `SDKClient` sa `src/main/java/com/microsoft/mcp/sample/client/` folder at idagdag ang mga sumusunod na import:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Kailangan mong idagdag ang mga sumusunod na dependency sa iyong `Cargo.toml` file.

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

Mula roon, maaari mong i-import ang mga kinakailangang library sa code ng client mo.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Magpatuloy naman tayo sa paggawa ng instance.

### -2- Paggawa ng instance ng client at transportasyon

Kailangan nating gumawa ng instance ng transportasyon at ng client:

#### TypeScript

Tukuyin nang hayagan ang rebisyon. `connect()` Nagsasagawa ang `server/discover`; kung hindi iniaalok ng server ang bersyong ito, mabibigo ito sa halip na tahimik na bumalik sa mas lumang bersyon.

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

Sa halimbawang ito, `StdioServerParameters` tumutukoy sa proseso ng server.
`main` kinokonekta ang client, nagpapadala ng discovery request, sinusuri ang tugon,
at ginagamit ang mga kakayahang inanunsyo ng server. Pinapatakbo ng entry point ang `main`
gamit ang `asyncio.run`.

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

Sa naunang code, ginawa natin ang sumusunod:

- Nag-import ng mga kinakailangang library.
- Gumawa ng stdio transport at client `mcpClient`. Gagamitin natin ang huli para maglista at tumawag ng mga feature sa MCP Server.

Tumuturo ang argumento sa isang na-compile na server DLL. Buuin ang katabing
[server project](./solution/server/README.md) bago patakbuhin ang client na ito.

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

Sa naunang code, ginawa natin ang sumusunod:

- Gumawa ng main method na nagse-set up ng Streamable HTTP transport na nakaturo sa `http://localhost:8080`; nakikipag-ugnayan ito sa default na MCP endpoint ng server, `/mcp`.
- Gumawa ng client class na tumatanggap sa transportasyon bilang parameter ng constructor.
- Gumawa ng synchronous client mula sa `io.modelcontextprotocol.modern` package ng opisyal na SDK at magsagawa ng discovery `2026-07-28`.
- Gamitin ang `HttpClientMcpTransport` para sa Streamable HTTP sa bawat request, nang walang legacy initialization o mga protocol session.

#### Rust

Sinisimulan ng Rust client na kasama sa repository ang server mula sa `03-GettingStarted/01-first-server/solution/rust`. Gumagamit ito ng discovery na ang `2026-07-28` lamang ang pinipiling bersyon.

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

### -3- Paglilista ng mga feature ng server

Mayroon na tayong client na makakakonekta kapag pinatakbo ang program. Gayunman, hindi pa nito aktuwal na naililista ang mga feature nito, kaya iyon naman ang gagawin natin:

#### TypeScript

Suriin ang mga inanunsyong feature ng server:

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

Dito, inililista natin ang mga available na resource, `list_resources()` at tool, `list_tools` at ipinapakita ang mga ito.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Ipinapakita sa itaas kung paano natin maililista ang mga tool sa server. Pagkatapos, ipinapakita natin ang pangalan ng bawat tool.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Sa naunang code, ginawa natin ang sumusunod:

- Tinawag ang `client.tools().list()` para makuha ang mga tool ng server.
- Nakatanggap ng `ListToolsResult` na naglalaman ng impormasyon tungkol sa lahat ng tool, kabilang ang mga pangalan, paglalarawan, at input schema ng mga ito.

Hindi na tinutukoy ng protocol ang `ping`. Kapag kailangan mong tingnan ang suporta sa bersyon o mga kakayahan, tawagin ang `server/discover`.

Mahusay, nakuha na natin ang lahat ng feature. Ang tanong naman ay kailan natin gagamitin ang mga ito? Simple lang ang client na ito; ibig sabihin, kailangan nating tahasang tawagin ang mga feature kapag gusto natin ang mga ito. Sa susunod na kabanata, gagawa tayo ng mas advanced na client na may sarili nitong large language model o LLM. Sa ngayon, tingnan natin kung paano natin matatawag ang mga feature sa server:

#### Rust

Sa `main` function, pagkatapos mong ikonekta ang client, basahin ang impormasyon ng server at ilista ang ilan sa mga feature nito. Walang `initialize` handshake; dala ng bawat request ang sarili nitong metadata ng protocol.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Pagtawag sa mga feature

Para matawag ang mga feature, kailangan nating tiyaking tinutukoy natin ang mga tamang argumento at, sa ilang pagkakataon, ang pangalan ng feature na gusto nating tawagin.

#### TypeScript

Basahin ang pagbati, kunin ang review prompt, at tawagin ang addition:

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

Sa naunang code, ginawa natin ang sumusunod:

- Tumawag ng resource na tinatawag na `greeting` gamit ang `read_resource`.
- Tumawag ng tool na tinatawag na `add` gamit ang `call_tool`.

#### .NET

1. Magdagdag tayo ng code para tumawag ng tool:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Narito ang code para pangasiwaan at ipakita ang resulta:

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

Sa naunang code, ginawa natin ang sumusunod:

- Tumawag ng mga calculator tool gamit ang `client.tool(...).arguments(...).call()` builder ng modernong SDK.
- Tinutukoy ng bawat pagtawag sa tool ang pangalan ng tool at isang `Map` ng mga argumentong kailangan ng tool na iyon.
- Inaasahan ng mga tool ng server ang mga partikular na pangalan ng parameter (gaya ng "a", "b" para sa mga operasyong pangmatematika).
- Ibinabalik ang mga resulta bilang `CallToolResult` mga object na naglalaman ng tugon mula sa server.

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

### -5- Patakbuhin ang client

Para patakbuhin ang client, i-type ang sumusunod na command sa terminal:

#### TypeScript

Mula sa `solution/typescript`, patakbuhin:

```sh
npm ci
npm run build
npm run client
```

Sinisimulan ng client ang katabing `build/index.js` server; hindi na kailangan ng hiwalay na terminal para sa server.

#### Python

Mula sa `solution/python`, sundin ang mga
[tagubilin sa pag-setup](./solution/python/README.md), pagkatapos ay patakbuhin:

```sh
python client.py
```

#### .NET

Buuin ang katabing [server project](./solution/server/README.md), pagkatapos ay patakbuhin ang
client mula sa `solution/dotnet`:

```sh
dotnet run
```

#### Java

Tiyaking tumatakbo muna ang MCP server mo sa `http://localhost:8080`. Pagkatapos, patakbuhin ang client:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Bilang alternatibo, maaari mong patakbuhin ang kumpletong client project na nasa folder ng solusyon `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Mula sa `solution/rust`, sundin ang
[gabay sa pag-setup ng Rust](./solution/rust/README.md), pagkatapos ay patakbuhin:

```bash
cargo fmt
cargo run
```

## Takdang-aralin

Sa takdang-araling ito, gagamitin mo ang mga natutuhan mo sa paggawa ng client para gumawa ng sarili mong client.

Narito ang isang server na maaari mong gamitin at tawagin sa pamamagitan ng code ng client mo. Tingnan kung makapagdaragdag ka ng mga feature sa server para maging mas kawili-wili ito.

### TypeScript

Gamitin ang kasalukuyang server na ito para sa takdang-aralin. Magdagdag ng isa pang tool, pagkatapos ay palawakin ang naka-pin na client para matawag ito:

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

Tingnan ang mga opisyal na halimbawa kung paano magdagdag ng [mga prompt](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) at [mga resource](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Tingnan din ang link na ito kung paano tumawag ng [mga prompt at resource](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Sa [nakaraang seksyon](../../../../03-GettingStarted/01-first-server), natutuhan mo kung paano gumawa ng simpleng MCP server gamit ang Rust. Maaari mo itong dagdagan pa o tingnan ang link na ito para sa iba pang halimbawa ng MCP server na nakabatay sa Rust: [Mga Halimbawa ng MCP Server](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solusyon

Naglalaman ang **folder ng solusyon** ng mga client para sa iba't ibang wika. Ang ilan ay naglulunsad ng
lokal na server, samantalang kumokonekta ang Java client sa hiwalay na tumatakbong server.
Magkakaiba ang mga kakayahan at paraan ng pag-setup; sundin ang README para sa wika mo.

### 📁 Istruktura ng Solusyon

Pumili ng wika sa [indeks ng solusyon](./solution/README.md). May sarili itong
mga project file at gabay sa pag-setup. Naglalaman ang `solution/server` directory
ng karagdagang .NET server.

### 🚀 Kasama sa Bawat Solusyon

May kasamang project o script at README ang solusyon para sa bawat wika
na naglalaman ng mga tagubilin sa pag-setup at pagpapatakbo.

### 📖 Paggamit sa mga Solusyon

Sundin ang README ng napiling wika para mag-install ng mga dependency, buuin at patakbuhin
ang client. **Halimbawang output ng TypeScript** may kasamang prompt object at pagbati
template, teksto ng resource at resulta ng tool. Halimbawa:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Para sa kumpletong dokumentasyon at sunod-sunod na tagubilin, tingnan ang: **[📖 Dokumentasyon ng Solusyon](./solution/README.md)**

## 🎯 Mga Kumpletong Halimbawa

Ipinapakita ng mga standalone na halimbawang ito ang iba’t ibang operasyon ng client. Hindi
pare-pareho ang mga feature na ipinapatupad ng mga ito o ang transport na ginagamit.

### Mga Available na Kumpletong Halimbawa

| Wika | File | Paglalarawan |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java client na gumagamit ng Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Kumpletong C# client na gumagamit ng stdio transport at awtomatikong pagsisimula ng server |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript client na nagpapakita ng tools, isang resource at isang prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Async Python client na sumusunod sa mga pagination cursor upang mailista ang lahat ng available na tool |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Kasalukuyang Rust client na gumagamit ng Tokio para sa mga async na operasyon |

**Ano ang pumalit dito:** Inalis ang dobleng Rust listing dahil ginamit nito
ang legacy lifecycle at isang path ng kapatid na server na wala naman. Gamitin ang runnable na
[Rust solution](./solution/rust/README.md), na pumipili ng modernong discovery.
Tingnan ang [changelog ng 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
para sa inalis na handshake.

### Pagsisimula sa mga Kumpletong Halimbawa

1. **Piliin ang gusto mong wika** mula sa talahanayan sa itaas
2. **Suriin ang kumpletong example file** upang maunawaan ang buong implementasyon
3. **Patakbuhin ang halimbawa** gamit ang [`complete_examples.md`](./complete_examples.md)
   o ang gabay sa Rust solution
4. **Baguhin at palawakin** ang halimbawa para sa partikular mong gamit

Para sa detalyadong dokumentasyon tungkol sa pagpapatakbo at pag-customize ng mga halimbawang ito, tingnan ang: **[📖 Dokumentasyon ng mga Kumpletong Halimbawa](./complete_examples.md)**

### 💡 Solution kumpara sa mga Kumpletong Halimbawa

| **Folder ng Solution** | **Mga Kumpletong Halimbawa** |
|--------------------|--------------------- |
| Buong istruktura ng proyekto na may mga build file | Mga implementasyong nasa iisang file |
| Handa nang patakbuhin kasama ang mga dependency | Mga halimbawang code na nakatuon sa partikular na paksa |
| Proyektong partikular sa wika | Sanggunian para sa pag-aaral |
| Mga tool na partikular sa wika | Paghahambing sa iba’t ibang wika |

Kapaki-pakinabang ang dalawang paraang ito — gamitin ang **folder ng solution** para sa mga kumpletong proyekto at ang **mga kumpletong halimbawa** para sa pag-aaral at sanggunian.

## Mahahalagang Punto

Narito ang mahahalagang puntong dapat tandaan tungkol sa mga client sa kabanatang ito:

- Maaaring gamitin upang tuklasin at tawagin ang mga feature sa server.
- Maaaring magsimula ng server kasabay ng pagsisimula nito (gaya ng sa kabanatang ito) ngunit maaari ring kumonekta ang mga client sa mga tumatakbo nang server.
- Mahusay itong paraan upang subukan ang mga kakayahan ng server kasabay ng mga alternatibo tulad ng Inspector na inilarawan sa nakaraang kabanata.

## Suriin ang iyong pagkaunawa

Bakit ilista muna ang mga tool bago tumawag ng isa? Ipinapaalam ng listahan sa client kung aling mga tool ang
available at kung anong input ang inaasahan ng bawat tool.

## Mga Karagdagang Sanggunian

- [Pagbuo ng mga client sa MCP](https://modelcontextprotocol.io/quickstart/client)

## Mga Sample

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## Ano ang Susunod

- Susunod: [Paglikha ng client gamit ang LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->