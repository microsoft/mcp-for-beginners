# క్లయింట్‌ను సృష్టించడం

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **అంచనా సమయం:** సెటప్ సమయం మినహాయించి 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [మీ మొదటి సర్వర్](../01-first-server/README.md).

**ప్రయాణం:** [మునుపటి: మొదటి సర్వర్](../01-first-server/README.md) |
[తదుపరి: LLMతో క్లయింట్](../03-llm-client/README.md).

క్లయింట్లు అనేవి MCP సర్వర్‌తో నేరుగా సంభాషించి వనరులు, టూల్స్, ప్రాంప్ట్‌లను అభ్యర్థించే అనుకూల అప్లికేషన్‌లు లేదా స్క్రిప్ట్‌లు. సర్వర్‌తో పరస్పర చర్య కోసం గ్రాఫికల్ ఇంటర్‌ఫేస్‌ను అందించే ఇన్‌స్పెక్టర్ టూల్‌ను ఉపయోగించడానికి భిన్నంగా, మీ స్వంత క్లయింట్‌ను రాయడం ద్వారా ప్రోగ్రామాటిక్, ఆటోమేటెడ్ పరస్పర చర్యలు సాధ్యమవుతాయి. దీనివల్ల డెవలపర్లు MCP సామర్థ్యాలను తమ వర్క్‌ఫ్లోల్లో ఏకీకృతం చేయవచ్చు, పనులను ఆటోమేట్ చేయవచ్చు, నిర్దిష్ట అవసరాలకు అనుగుణంగా అనుకూల పరిష్కారాలను రూపొందించవచ్చు.

## అవలోకనం

ఈ పాఠంలో Model Context Protocolలోని క్లయింట్ల భావనను పరిచయం చేస్తాము (MCP) పర్యావరణ వ్యవస్థ. మీ స్వంత క్లయింట్‌ను ఎలా రాయాలో, దాన్ని MCP సర్వర్‌కు ఎలా కనెక్ట్ చేయాలో నేర్చుకుంటారు.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- క్లయింట్ ఏమి చేయగలదో అర్థం చేసుకోవడం.
- మీ స్వంత క్లయింట్‌ను రాయడం.
- క్లయింట్‌ను MCP సర్వర్‌తో కనెక్ట్ చేసి పరీక్షించి, అది ఆశించిన విధంగా పనిచేస్తోందని నిర్ధారించడం.

## క్లయింట్‌ను రాయడానికి ఏమేమి అవసరం?

క్లయింట్‌ను రాయడానికి, మీరు ఈ పనులు చేయాలి:

- **సరైన లైబ్రరీలను దిగుమతి చేసుకోండి**. మునుపటిలాగే అదే లైబ్రరీని ఉపయోగిస్తారు; నిర్మాణాలు మాత్రమే వేరుగా ఉంటాయి.
- **క్లయింట్‌ను ఇన్‌స్టాంటియేట్ చేయండి**. దీనిలో క్లయింట్ ఇన్‌స్టాన్స్‌ను సృష్టించి, ఎంచుకున్న ట్రాన్స్‌పోర్ట్ పద్ధతికి కనెక్ట్ చేయాలి.
- **ఏ వనరులను జాబితా చేయాలో నిర్ణయించండి**. మీ MCP సర్వర్‌లో వనరులు, టూల్స్, ప్రాంప్ట్‌లు ఉంటాయి; వీటిలో దేనిని జాబితా చేయాలో మీరు నిర్ణయించాలి.
- **హోస్ట్ అప్లికేషన్‌లో క్లయింట్‌ను ఏకీకృతం చేయండి**. సర్వర్ సామర్థ్యాలు తెలిసిన తర్వాత, మీ హోస్ట్ అప్లికేషన్‌లో దాన్ని ఏకీకృతం చేయాలి. అప్పుడు వినియోగదారు ప్రాంప్ట్ లేదా ఇతర ఆదేశాన్ని టైప్ చేస్తే, దానికి సంబంధించిన సర్వర్ ఫీచర్ అమలవుతుంది.

ఇప్పుడు మనం చేయబోయే పని గురించి ఉన్నత స్థాయిలో అర్థం చేసుకున్నాం కాబట్టి, తర్వాత ఒక ఉదాహరణను చూద్దాం.

### మొదట ఏ అభ్యర్థన వస్తుంది?

లో `2026-07-28` ఏదీ లేదు `initialize` హ్యాండ్‌షేక్, తప్పనిసరిగా చేయాల్సిన మొదటి కాల్ ఏదీ లేవు.
ప్రతి అభ్యర్థనలో దాని ప్రోటోకాల్ వెర్షన్, క్లయింట్ సామర్థ్యాలు ఉంటాయి `_meta`,
కాబట్టి ఈ రెండూ మొదటి అభ్యర్థనలుగా చెల్లుబాటు అవుతాయి:

| మొదటి అభ్యర్థన | క్లయింట్ దీన్ని ఎంచుకున్నప్పుడు | సర్వర్ తిరిగి ఇచ్చేది |
| --- | --- | --- |
| `server/discover` | మరేదైనా చేసే ముందు మద్దతు ఉన్న వెర్షన్‌లు, సర్వర్ సామర్థ్యాలు కావాలని ఇది కోరుతుంది. | `supportedVersions`, సామర్థ్యాలు, సర్వర్ సమాచారం. |
| `tools/list` (లేదా మరేదైనా సాధారణ అభ్యర్థన) | తనకు కావాల్సిన వెర్షన్ ఇప్పటికే దానికి తెలుసు. | సాధారణ ఫలితం, లేదా `-32022` వెర్షన్ తప్పయితే మద్దతు ఉన్న వెర్షన్‌లతో కూడిన |

సర్వర్లు తప్పనిసరిగా అమలు చేయాలి `server/discover`; క్లయింట్లు దీన్ని ఐచ్ఛికంగా కాల్ చేయవచ్చు. కింద ఉన్న అనేక
ఉదాహరణలు ముందుగా డిస్కవరీ చేస్తాయి; అది ఆ క్లయింట్లు ఎంచుకున్న విధానం మాత్రమే,
ప్రోటోకాల్ నియమం కాదు. ఈ `first-request-without-discovery` దశ
[3.17 వైర్ ట్రాన్స్‌క్రిప్ట్‌లోని](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) దీనిని నిరూపిస్తుంది:
నిజమైన సర్వర్‌తో మరో క్రమం కూడా పనిచేస్తుంది.

స్థానిక కోడ్, ప్రాసెస్ అనుమతులతో ఐచ్ఛికంగా సాధన చేయడానికి, ఈ వ్యాయామాన్ని ప్రయత్నించండి:
[Python stdio కోడ్-లుకప్ వ్యాయామం](./solution/python/code-lookup/README.md).
ఇది తాత్కాలిక రిపాజిటరీని ఉపయోగిస్తుంది; మోడల్ లేదా క్లౌడ్ ఖాతా అవసరం లేదు.

### ఉదాహరణ క్లయింట్

ఈ ఉదాహరణ క్లయింట్‌ను చూద్దాం:

### TypeScript

ఈ పూర్తి క్లయింట్‌ను ఇక్కడి నుంచి అమలు చేయవచ్చు `solution/typescript` తర్వాత `npm ci` మరియు `npm run build`:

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

చెక్-ఇన్ చేసిన క్లయింట్‌లోని `for...in` లూప్ వనరుల సూచికలను ముద్రిస్తుంది; వనరుల
పేర్లను కాదు. సర్వర్‌లో నిర్దిష్ట వనరులు ఏవీ జాబితా చేయకపోతే, అది
వనరుల సూచికలను ముద్రించదు; టెంప్లేట్‌లు విడిగా జాబితా అవుతాయి.

## వ్యాయామం: క్లయింట్‌ను రాయడం

పైన చెప్పినట్లుగా, కోడ్‌ను నెమ్మదిగా వివరంగా చూద్దాం; మీకు ఇష్టమైతే మాతో పాటు కోడ్ కూడా రాయండి.
ఒక భాషను ఎంచుకోండి. కింది స్నిపెట్‌లు ఒకదానిపై మరొకటి ఆధారపడి ఉంటాయి; Python కోసం,
జాబితా, ఆహ్వాన స్నిపెట్‌లను కనెక్ట్ అయిన `async with`
బ్లాక్‌లో, అది నిష్క్రమించే ముందు ఉంచండి. లింక్ చేసిన పరిష్కారాల్లో పూర్తి ఫైళ్లు ఉన్నాయి.

### -1- లైబ్రరీలను దిగుమతి చేసుకోండి

క్లయింట్, ట్రాన్స్‌పోర్ట్ లైబ్రరీలను దిగుమతి చేసుకోండి. దీనితో **stdio**, క్లయింట్ ఒక
స్థానిక సర్వర్‌ను ప్రారంభించి, దాని ప్రామాణిక ఇన్‌పుట్, అవుట్‌పుట్ ద్వారా సందేశాలను మార్పిడి చేస్తుంది.
వేరే చోట హోస్ట్ చేసిన సర్వర్ కోసం, చూడండి
[Streamable HTTP](../06-http-streaming/README.md). పాత HTTP+SSE
ట్రాన్స్‌పోర్ట్ నిలిపివేయబడింది; కొత్త అమలుల్లో దీన్ని ఉపయోగించవద్దు.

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

Java కోసం, మునుపటి వ్యాయామంలోని MCP సర్వర్‌కు కనెక్ట్ అయ్యే క్లయింట్‌ను సృష్టిస్తారు. అదే Java Spring Boot ప్రాజెక్ట్ నిర్మాణాన్ని ఉపయోగించి [MCP సర్వర్‌తో ప్రారంభించడం](../../../../03-GettingStarted/01-first-server/solution/java)కొత్త Java క్లాస్‌ను సృష్టించి, దానికి ఈ పేరు పెట్టండి `SDKClient` ఫోల్డర్‌లో `src/main/java/com/microsoft/mcp/sample/client/` కింది దిగుమతులను జోడించండి:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

మీ `Cargo.toml` ఫైల్‌కు కింది డిపెండెన్సీలను జోడించాలి.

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

అక్కడి నుంచి, మీ క్లయింట్ కోడ్‌లో అవసరమైన లైబ్రరీలను దిగుమతి చేసుకోవచ్చు.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

ఇప్పుడు ఇన్‌స్టాంటియేషన్‌కు వెళ్దాం.

### -2- క్లయింట్, ట్రాన్స్‌పోర్ట్‌ను ఇన్‌స్టాంటియేట్ చేయడం

ట్రాన్స్‌పోర్ట్, క్లయింట్‌ల ఇన్‌స్టాన్స్‌లను సృష్టించాలి:

#### TypeScript

రివిజన్‌ను స్పష్టంగా పిన్ చేయండి. `connect()` అమలు చేస్తుంది `server/discover`; ఈ వెర్షన్‌ను అందించని సర్వర్, నిశ్శబ్దంగా పాత వెర్షన్‌కు తగ్గకుండా విఫలమవుతుంది.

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

ఈ ఉదాహరణలో, `StdioServerParameters` సర్వర్ ప్రాసెస్‌ను గుర్తిస్తుంది.
`main` క్లయింట్‌ను కనెక్ట్ చేసి, డిస్కవరీ అభ్యర్థనను పంపి, ప్రతిస్పందనను ధృవీకరించి,
సర్వర్ ప్రకటించిన సామర్థ్యాలను స్వీకరిస్తుంది. ఎంట్రీ పాయింట్ అమలు చేస్తుంది `main`
దీనితో `asyncio.run`.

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

పైనున్న కోడ్‌లో మనం:

- అవసరమైన లైబ్రరీలను దిగుమతి చేసుకున్నాం.
- stdio ట్రాన్స్‌పోర్ట్‌ను సృష్టించి, క్లయింట్‌ను సృష్టించాం `mcpClient`. MCP సర్వర్‌లోని ఫీచర్‌లను జాబితా చేయడానికి, అమలు చేయడానికి రెండోది ఉపయోగిస్తాం.

ఈ ఆర్గ్యుమెంట్ కంపైల్ చేసిన సర్వర్ DLLను సూచిస్తుంది. ఈ క్లయింట్‌ను అమలు చేయడానికి ముందు పక్కనే ఉన్న
[సర్వర్ ప్రాజెక్ట్‌ను](./solution/server/README.md) బిల్డ్ చేయండి.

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

పైనున్న కోడ్‌లో మనం:

- Streamable HTTP ట్రాన్స్‌పోర్ట్‌ను సెటప్ చేసే మెయిన్ మెథడ్‌ను సృష్టించాం; అది ఇక్కడికి సూచిస్తుంది `http://localhost:8080`; ఇది సర్వర్ డిఫాల్ట్ MCP ఎండ్‌పాయింట్‌తో సంభాషిస్తుంది, `/mcp`.
- ట్రాన్స్‌పోర్ట్‌ను కన్స్ట్రక్టర్ పారామీటర్‌గా స్వీకరించే క్లయింట్ క్లాస్‌ను సృష్టించాం.
- అధికారిక SDKలోని `io.modelcontextprotocol.modern` ప్యాకేజీ నుంచి సింక్రోనస్ క్లయింట్‌ను సృష్టించి, డిస్కవరీ చేయండి `2026-07-28`.
- ఉపయోగించండి `HttpClientMcpTransport` ప్రతి అభ్యర్థనకు Streamable HTTP కోసం; పాత ఇనిషియలైజేషన్ లేదా ప్రోటోకాల్ సెషన్‌లు అవసరం లేదు.

#### Rust

చెక్-ఇన్ చేసిన Rust క్లయింట్ సర్వర్‌ను ఇక్కడి నుంచి ప్రారంభిస్తుంది `03-GettingStarted/01-first-server/solution/rust`. ఇది డిస్కవరీ కోసం `2026-07-28` దీనినే తన ఏకైక ప్రాధాన్య వెర్షన్‌గా ఉపయోగిస్తుంది.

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

### -3- సర్వర్ ఫీచర్‌లను జాబితా చేయడం

ప్రోగ్రామ్ అమలైనప్పుడు కనెక్ట్ చేయగల క్లయింట్ ఇప్పుడు మన దగ్గర ఉంది. అయితే, అది తన ఫీచర్‌లను జాబితా చేయదు; కాబట్టి తర్వాత అది చేద్దాం:

#### TypeScript

సర్వర్ ప్రకటించిన ఫీచర్‌లను పరిశీలించండి:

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

ఇక్కడ అందుబాటులో ఉన్న వనరులు, `list_resources()` టూల్స్‌ను జాబితా చేసి, `list_tools` వాటిని ముద్రిస్తాం.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

సర్వర్‌లోని టూల్స్‌ను ఇలా జాబితా చేయవచ్చు. తర్వాత ప్రతి టూల్‌కు దాని పేరును ముద్రిస్తాం.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

పైనున్న కోడ్‌లో మనం:

- కాల్ చేశాం `client.tools().list()` సర్వర్‌లోని టూల్స్‌ను పొందడానికి.
- స్వీకరించాం `ListToolsResult` అన్ని టూల్స్ గురించిన సమాచారం—వాటి పేర్లు, వివరణలు, ఇన్‌పుట్ స్కీమాలు సహా—కలిగినది.

ప్రోటోకాల్‌లో ఇకపై నిర్వచించబడదు `ping`. వెర్షన్ మద్దతు లేదా సామర్థ్యాలను తనిఖీ చేయాల్సినప్పుడు, కాల్ చేయండి `server/discover`.

చాలా బాగుంది, ఇప్పుడు అన్ని ఫీచర్‌లను సేకరించాం. మరి వాటిని ఎప్పుడు ఉపయోగించాలి? ఈ క్లయింట్ చాలా సరళమైనది; అంటే, ఫీచర్‌లు కావాలనుకున్నప్పుడు మనమే స్పష్టంగా కాల్ చేయాలి. తదుపరి అధ్యాయంలో, దాని స్వంత పెద్ద భాషా మోడల్ (LLM)ను ఉపయోగించగల మరింత అధునాతన క్లయింట్‌ను సృష్టిస్తాం. అయితే ప్రస్తుతానికి, సర్వర్‌లోని ఫీచర్‌లను ఎలా అమలు చేయాలో చూద్దాం:

#### Rust

లోని `main` ఫంక్షన్‌లో, క్లయింట్‌ను కనెక్ట్ చేసిన తర్వాత సర్వర్ సమాచారాన్ని చదివి, దాని ఫీచర్‌లలో కొన్నింటిని జాబితా చేయండి. హ్యాండ్‌షేక్ ఏదీ లేదు; ప్రతి అభ్యర్థనలో దాని ప్రోటోకాల్ మెటాడేటా ఉంటుంది. `initialize` ప్రతి అభ్యర్థనలో దాని స్వంత ప్రోటోకాల్ మెటాడేటా ఉంటుంది.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- ఫీచర్‌లను అమలు చేయడం

ఫీచర్‌లను అమలు చేయడానికి, సరైన ఆర్గ్యుమెంట్‌లను పేర్కొన్నామని, కొన్ని సందర్భాల్లో అమలు చేయాలనుకున్న ఫీచర్ పేరు సరైనదని నిర్ధారించాలి.

#### TypeScript

శుభాకాంక్షలను చదివి, రివ్యూ ప్రాంప్ట్‌ను పొంది, కూడికను కాల్ చేయండి:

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

పైనున్న కోడ్‌లో మనం:

- అనే వనరును కాల్ చేశాం `greeting` ఉపయోగించి `read_resource`.
- అనే టూల్‌ను అమలు చేశాం `add` ఉపయోగించి `call_tool`.

#### .NET

1. టూల్‌ను కాల్ చేయడానికి కొంత కోడ్‌ను జోడిద్దాం:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ఫలితాన్ని ముద్రించడానికి, దాన్ని నిర్వహించే కోడ్ ఇదిగో:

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

పైనున్న కోడ్‌లో మనం:

- ఆధునిక SDKలోని `client.tool(...).arguments(...).call()` బిల్డర్‌ను ఉపయోగించి కాలిక్యులేటర్ టూల్స్‌ను కాల్ చేశాం.
- ప్రతి టూల్ కాల్‌లో టూల్ పేరు, ఆ టూల్‌కు అవసరమైన ఆర్గ్యుమెంట్‌ల `Map` సెట్ ఉంటాయి.
- సర్వర్ టూల్స్‌కు నిర్దిష్ట పారామీటర్ పేర్లు అవసరం (ఉదాహరణకు, గణిత కార్యకలాపాలకు "a", "b").
- ఫలితాలు `CallToolResult` సర్వర్ నుంచి వచ్చిన ప్రతిస్పందనను కలిగిన ఆబ్జెక్టులుగా తిరిగి ఇవ్వబడతాయి.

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

### -5- క్లయింట్‌ను అమలు చేయడం

క్లయింట్‌ను అమలు చేయడానికి, టెర్మినల్‌లో ఈ ఆదేశాన్ని టైప్ చేయండి:

#### TypeScript

నుంచి `solution/typescript`, అమలు చేయండి:

```sh
npm ci
npm run build
npm run client
```

క్లయింట్ పక్కనే ఉన్న `build/index.js` సర్వర్‌ను ప్రారంభిస్తుంది; సర్వర్ కోసం ప్రత్యేక టెర్మినల్ అవసరం లేదు.

#### Python

నుంచి `solution/python`, దాని
[సెటప్ సూచనలను](./solution/python/README.md)అనుసరించి, తర్వాత అమలు చేయండి:

```sh
python client.py
```

#### .NET

పక్కనే ఉన్న [సర్వర్ ప్రాజెక్ట్‌ను](./solution/server/README.md)బిల్డ్ చేసి, ఆపై అమలు చేయండి
క్లయింట్‌ను ఇక్కడి నుంచి `solution/dotnet`:

```sh
dotnet run
```

#### Java

మొదట, మీ MCP సర్వర్ ఇక్కడ నడుస్తోందని నిర్ధారించండి `http://localhost:8080`. తర్వాత క్లయింట్‌ను అమలు చేయండి:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

లేదా, పరిష్కారాల ఫోల్డర్‌లో అందించిన పూర్తి క్లయింట్ ప్రాజెక్ట్‌ను అమలు చేయవచ్చు `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

నుంచి `solution/rust`,
[Rust సెటప్ గైడ్‌ను](./solution/rust/README.md)అనుసరించి, తర్వాత అమలు చేయండి:

```bash
cargo fmt
cargo run
```

## అసైన్‌మెంట్

ఈ అసైన్‌మెంట్‌లో, క్లయింట్‌ను సృష్టించడం గురించి మీరు నేర్చుకున్నదాన్ని ఉపయోగించి మీ స్వంత క్లయింట్‌ను సృష్టిస్తారు.

మీ క్లయింట్ కోడ్ ద్వారా కాల్ చేయగల ఈ సర్వర్‌ను ఉపయోగించండి. సర్వర్‌ను మరింత ఆసక్తికరంగా చేయడానికి మరిన్ని ఫీచర్‌లను జోడించగలరో చూడండి.

### TypeScript

అసైన్‌మెంట్ కోసం ఈ ప్రస్తుత సర్వర్‌ను ఉపయోగించండి. మరో టూల్‌ను జోడించి, ఆపై పిన్ చేసిన క్లయింట్‌ను దాన్ని కాల్ చేసేలా విస్తరించండి:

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

జోడించడం గురించి అధికారిక ఉదాహరణలను చూడండి: [ప్రాంప్ట్‌లు](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) మరియు [వనరులు](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

ఇంకా, వీటిని ఎలా అమలు చేయాలో ఈ లింక్‌ను చూడండి: [ప్రాంప్ట్‌లు, వనరులు](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

లోని [మునుపటి విభాగంలో](../../../../03-GettingStarted/01-first-server), Rustతో సరళమైన MCP సర్వర్‌ను ఎలా సృష్టించాలో నేర్చుకున్నారు. దానిపైనే కొనసాగించవచ్చు లేదా Rust ఆధారిత మరిన్ని MCP సర్వర్ ఉదాహరణల కోసం ఈ లింక్‌ను చూడవచ్చు: [MCP సర్వర్ ఉదాహరణలు](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## పరిష్కారం

ఈ **పరిష్కారాల ఫోల్డర్‌లో** భాషల వారీగా క్లయింట్లు ఉన్నాయి. కొన్ని స్థానిక సర్వర్‌ను
ప్రారంభిస్తాయి; Java క్లయింట్ మాత్రం వేరుగా నడుస్తున్న సర్వర్‌కు కనెక్ట్ అవుతుంది.
సామర్థ్యాలు, సెటప్ భిన్నంగా ఉంటాయి; మీ భాషకు సంబంధించిన READMEను అనుసరించండి.

### 📁 పరిష్కార నిర్మాణం

లోని [పరిష్కారాల సూచికలో](./solution/README.md)ఒక భాషను ఎంచుకోండి. ప్రతి పరిష్కారానికి
దాని స్వంత ప్రాజెక్ట్ ఫైళ్లు, సెటప్ గైడ్ ఉంటాయి. ఈ `solution/server` డైరెక్టరీలో
అదనపు .NET సర్వర్ ఉంది.

### 🚀 ప్రతి పరిష్కారంలో ఏముంటుంది

ప్రతి భాష-నిర్దిష్ట పరిష్కారంలో ఒక ప్రాజెక్ట్ లేదా స్క్రిప్ట్, README ఉంటాయి
వాటిలో సెటప్, అమలు సూచనలు ఉంటాయి.

### 📖 పరిష్కారాలను ఉపయోగించడం

డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి, బిల్డ్ చేసి, అమలు చేయడానికి ఎంచుకున్న భాషకు సంబంధించిన READMEను అనుసరించండి
క్లయింట్‌ను. **TypeScript ఉదాహరణ అవుట్‌పుట్‌లో** ప్రాంప్ట్ ఆబ్జెక్ట్, శుభాకాంక్ష ఉంటాయి
టెంప్లేట్, రిసోర్స్ టెక్స్ట్ మరియు టూల్ ఫలితం. ఉదాహరణకు:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

పూర్తి డాక్యుమెంటేషన్ మరియు దశలవారీ సూచనల కోసం, చూడండి: **[📖 పరిష్కార డాక్యుమెంటేషన్](./solution/README.md)**

## 🎯 పూర్తి ఉదాహరణలు

ఈ స్వతంత్ర ఉదాహరణలు వివిధ క్లయింట్ ఆపరేషన్‌లను వివరిస్తాయి. ఇవి
అన్నీ ఒకే ఫీచర్‌లను అమలు చేయవు లేదా ఒకే ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించవు.

### అందుబాటులో ఉన్న పూర్తి ఉదాహరణలు

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP ఉపయోగించే Java క్లయింట్ |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | పూర్తి C# సర్వర్‌ను స్వయంచాలకంగా ప్రారంభించే stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించే క్లయింట్ |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | టూల్స్, రిసోర్స్ మరియు ప్రాంప్ట్‌ను చూపించే TypeScript క్లయింట్ |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | అందుబాటులో ఉన్న ప్రతి టూల్‌ను జాబితా చేయడానికి పేజినేషన్ కర్సర్‌లను అనుసరించే Async Python క్లయింట్ |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | అసింక్ ఆపరేషన్‌ల కోసం Tokioను ఉపయోగించే ప్రస్తుత Rust క్లయింట్ |

**దీని స్థానంలో వచ్చినది:** నకిలీ Rust జాబితాను తొలగించారు, ఎందుకంటే అది
పాత లైఫ్‌సైకిల్‌ను మరియు ఉనికిలో లేని పక్క సర్వర్ మార్గాన్ని ఉపయోగించింది. అమలు చేయగల
[Rust పరిష్కారాన్ని](./solution/rust/README.md)ఉపయోగించండి; అది ఆధునిక డిస్కవరీని ఎంచుకుంటుంది.
తొలగించిన హ్యాండ్‌షేక్ గురించి [2026-07-28 మార్పుల చిట్టా](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
చూడండి.

### పూర్తి ఉదాహరణలతో ప్రారంభించడం

1. **మీకు నచ్చిన భాషను ఎంచుకోండి** పై పట్టిక నుంచి
2. **పూర్తి ఉదాహరణ ఫైల్‌ను పరిశీలించండి** పూర్తి అమలును అర్థం చేసుకోవడానికి
3. **ఉదాహరణను నడపండి** దీన్ని ఉపయోగించి [`complete_examples.md`](./complete_examples.md)
   లేదా Rust పరిష్కార మార్గదర్శిని ఉపయోగించి
4. **మార్చి విస్తరించండి** మీ నిర్దిష్ట వినియోగ సందర్భానికి అనుగుణంగా ఉదాహరణను

ఈ ఉదాహరణలను అమలు చేయడం మరియు అనుకూలీకరించడం గురించి వివరమైన డాక్యుమెంటేషన్ కోసం, చూడండి: **[📖 పూర్తి ఉదాహరణల డాక్యుమెంటేషన్](./complete_examples.md)**

### 💡 పరిష్కారం వర్సెస్ పూర్తి ఉదాహరణలు

| **పరిష్కార ఫోల్డర్** | **పూర్తి ఉదాహరణలు** |
|--------------------|--------------------- |
| బిల్డ్ ఫైల్‌లతో కూడిన పూర్తి ప్రాజెక్ట్ నిర్మాణం | ఒకే ఫైల్‌లోని అమలులు |
| డిపెండెన్సీలతో వెంటనే అమలు చేయడానికి సిద్ధంగా ఉంటాయి | నిర్దిష్ట అంశాలపై దృష్టి పెట్టిన కోడ్ ఉదాహరణలు |
| భాష-నిర్దిష్ట ప్రాజెక్ట్ | అభ్యాస సూచన |
| భాష-నిర్దిష్ట టూలింగ్ | భాషల మధ్య పోలిక |

రెండు విధానాలూ ఉపయోగకరమైనవే — **పరిష్కార ఫోల్డర్‌ను** పూర్తి ప్రాజెక్టుల కోసం, **పూర్తి ఉదాహరణలను** నేర్చుకోవడానికి మరియు సూచన కోసం ఉపయోగించండి.

## ముఖ్యాంశాలు

క్లయింట్‌ల గురించి ఈ అధ్యాయంలోని ముఖ్యాంశాలు ఇవి:

- సర్వర్‌లోని ఫీచర్‌లను కనుగొనడానికి మరియు వాటిని అమలు చేయడానికి ఉపయోగించవచ్చు.
- తాను ప్రారంభమవుతున్నప్పుడు సర్వర్‌ను కూడా ప్రారంభించగలదు (ఈ అధ్యాయంలో ఉన్నట్లుగా) అయితే క్లయింట్‌లు ఇప్పటికే నడుస్తున్న సర్వర్‌లకూ కనెక్ట్ కావచ్చు.
- మునుపటి అధ్యాయంలో వివరించిన Inspector వంటి ప్రత్యామ్నాయాలతో పాటు, సర్వర్ సామర్థ్యాలను పరీక్షించడానికి ఇది గొప్ప మార్గం.

## మీ అవగాహనను తనిఖీ చేసుకోండి

ఒక టూల్‌ను పిలవడానికి ముందు టూల్‌లను ఎందుకు జాబితా చేయాలి? ఆ జాబితా క్లయింట్‌కు ఏ టూల్స్
అందుబాటులో ఉన్నాయో, ప్రతి టూల్‌కు ఎలాంటి ఇన్‌పుట్ అవసరమో తెలియజేస్తుంది.

## అదనపు వనరులు

- [MCPలో క్లయింట్‌లను రూపొందించడం](https://modelcontextprotocol.io/quickstart/client)

## నమూనాలు

- [Java కాలిక్యులేటర్](../samples/java/calculator/README.md)
- [.NET కాలిక్యులేటర్](../../../../03-GettingStarted/samples/csharp)
- [JavaScript కాలిక్యులేటర్](../samples/javascript/README.md)
- [TypeScript కాలిక్యులేటర్](../samples/typescript/README.md)
- [Python కాలిక్యులేటర్](../../../../03-GettingStarted/samples/python)
- [Rust కాలిక్యులేటర్](../../../../03-GettingStarted/samples/rust)

## తర్వాత ఏమిటి

- తర్వాత: [LLMతో క్లయింట్‌ను సృష్టించడం](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->