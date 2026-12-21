# క్లయింట్‌ను సృష్టించడం

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **ప్రణాళిక అంచనా:** సెటప్ సమయాన్ని మినహాయించి 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [మీ మొదటి సర్వర్](../01-first-server/README.md).

**ప్రయాణం:** [మునుపటి: మొదటి సర్వర్](../01-first-server/README.md) |
[తదుపరి: LLMతో క్లయింట్](../03-llm-client/README.md).

క్లయింట్లు అనేవి MCP Serverతో నేరుగా కమ్యూనికేట్ చేసి వనరులు, టూల్స్, ప్రాంప్ట్‌లను అభ్యర్థించే అనుకూల అప్లికేషన్‌లు లేదా స్క్రిప్ట్‌లు. సర్వర్‌తో పరస్పర చర్యకు గ్రాఫికల్ ఇంటర్‌ఫేస్‌ను అందించే ఇన్‌స్పెక్టర్ టూల్‌ను ఉపయోగించడానికి భిన్నంగా, మీ స్వంత క్లయింట్‌ను రాయడం ద్వారా ప్రోగ్రామాటిక్, ఆటోమేటెడ్ పరస్పర చర్యలు సాధ్యమవుతాయి. దీని వల్ల డెవలపర్లు తమ సొంత వర్క్‌ఫ్లోల్లో MCP సామర్థ్యాలను అనుసంధానించవచ్చు, పనులను ఆటోమేట్ చేయవచ్చు, నిర్దిష్ట అవసరాలకు తగిన అనుకూల పరిష్కారాలను రూపొందించవచ్చు.

## అవలోకనం

ఈ పాఠం Model Context Protocol (MCP) పర్యావరణ వ్యవస్థలోని క్లయింట్ల భావనను పరిచయం చేస్తుంది. మీ స్వంత క్లయింట్‌ను ఎలా రాయాలో, దాన్ని MCP Serverకు ఎలా అనుసంధానించాలో నేర్చుకుంటారు.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- క్లయింట్ ఏమి చేయగలదో అర్థం చేసుకోవడం.
- మీ స్వంత క్లయింట్‌ను రాయడం.
- క్లయింట్ సరిగ్గా పనిచేస్తోందని నిర్ధారించడానికి దాన్ని MCP serverతో అనుసంధానించి పరీక్షించడం.

## క్లయింట్‌ను రాయడానికి ఏమేమి అవసరం?

క్లయింట్‌ను రాయడానికి మీరు ఈ పనులు చేయాలి:

- **సరైన లైబ్రరీలను దిగుమతి చేసుకోండి**. మునుపటిలాగే అదే లైబ్రరీని ఉపయోగిస్తారు, అయితే వేర్వేరు నిర్మాణాలను ఉపయోగిస్తారు.
- **క్లయింట్‌ను ఇన్‌స్టాన్షియేట్ చేయండి**. దీనిలో క్లయింట్ ఇన్‌స్టాన్స్‌ను సృష్టించి, ఎంచుకున్న ట్రాన్స్‌పోర్ట్ పద్ధతికి దాన్ని అనుసంధానించాలి.
- **ఏ వనరులను జాబితా చేయాలో నిర్ణయించండి**. మీ MCP serverలో వనరులు, టూల్స్, ప్రాంప్ట్‌లు ఉంటాయి; వీటిలో దేనిని జాబితా చేయాలో మీరు నిర్ణయించాలి.
- **క్లయింట్‌ను హోస్ట్ అప్లికేషన్‌లో అనుసంధానించండి**. సర్వర్ సామర్థ్యాలు తెలిసిన తర్వాత, వినియోగదారు ప్రాంప్ట్ లేదా ఇతర ఆదేశాన్ని నమోదు చేసినప్పుడు సంబంధిత సర్వర్ ఫీచర్ ప్రారంభమయ్యేలా దాన్ని మీ హోస్ట్ అప్లికేషన్‌లో అనుసంధానించాలి.

మనం చేయబోయే పని గురించి స్థూలంగా అర్థం చేసుకున్నాం కాబట్టి, ఇప్పుడు ఒక ఉదాహరణను చూద్దాం.

### ముందుగా ఏ అభ్యర్థన వస్తుంది?

లో `2026-07-28` ఏదీ లేదు `initialize` హ్యాండ్‌షేక్, తప్పనిసరిగా చేయాల్సిన మొదటి కాల్ ఉండవు.
ప్రతి అభ్యర్థనలో దాని ప్రోటోకాల్ వెర్షన్, క్లయింట్ సామర్థ్యాలు ఉంటాయి `_meta`,
కాబట్టి ఈ రెండూ మొదటి అభ్యర్థనలుగా చెల్లుబాటు అవుతాయి:

| మొదటి అభ్యర్థన | క్లయింట్ దీన్ని ఎంచుకున్నప్పుడు | సర్వర్ తిరిగి ఇచ్చేది |
| --- | --- | --- |
| `server/discover` | మరేదైనా చేయడానికి ముందు మద్దతు ఉన్న వెర్షన్‌లు, సర్వర్ సామర్థ్యాలు తెలుసుకోవాలనుకుంటుంది. | `supportedVersions`, సామర్థ్యాలు, సర్వర్ సమాచారం. |
| `tools/list` (లేదా మరేదైనా సాధారణ అభ్యర్థన) | తనకు కావాల్సిన వెర్షన్ ఇప్పటికే దానికి తెలుసు. | సాధారణ ఫలితం, లేదా `-32022` వెర్షన్ తప్పయితే మద్దతు ఉన్న వెర్షన్‌లతో కూడిన |

సర్వర్లు తప్పనిసరిగా అమలు చేయాలి `server/discover`; క్లయింట్లు దీన్ని ఐచ్ఛికంగా కాల్ చేయవచ్చు. దిగువన ఉన్న అనేక
ఉదాహరణలు ముందుగా కనుగొంటాయి; అది ఆ క్లయింట్లు తీసుకున్న ఎంపిక మాత్రమే,
ప్రోటోకాల్ నియమం కాదు. లోని `first-request-without-discovery` దశ
[3.17 వైర్ ట్రాన్స్‌క్రిప్ట్](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) దీన్ని
నిజమైన సర్వర్‌తో మరో క్రమం కూడా పనిచేస్తుందని నిరూపిస్తుంది.

లోకల్ కోడ్, ప్రాసెస్ అనుమతులతో ఐచ్ఛికంగా సాధన చేయాలనుకుంటే, ఈ వ్యాయామాన్ని ప్రయత్నించండి:
[Python stdio కోడ్-లుకప్ వ్యాయామం](./solution/python/code-lookup/README.md).
ఇది తాత్కాలిక రిపాజిటరీని ఉపయోగిస్తుంది; మోడల్ లేదా క్లౌడ్ ఖాతా అవసరం లేదు.

### క్లయింట్ ఉదాహరణ

ఈ క్లయింట్ ఉదాహరణను చూద్దాం:

### TypeScript

ఈ పూర్తి క్లయింట్ దీని నుంచి నడుస్తుంది `solution/typescript` తర్వాత `npm ci` మరియు `npm run build`:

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

చెక్‌ఇన్ చేసిన క్లయింట్‌లోని `for...in` లూప్ వనరుల సూచికలను ముద్రిస్తుంది, వనరుల
పేర్లను కాదు. సర్వర్‌లో నిర్దిష్ట
వనరులు ఏవీ జాబితా చేయకపోతే ఇది వనరుల సూచికలను ముద్రించదు; టెంప్లేట్‌లు విడిగా జాబితా చేయబడతాయి.

## వ్యాయామం: క్లయింట్‌ను రాయడం

పైన చెప్పినట్లుగా, కోడ్‌ను నెమ్మదిగా వివరిస్తాం; మీకు కావాలంటే మాతో పాటు కోడ్ రాయండి.
ఒక భాషను ఎంచుకోండి. కింది స్నిపెట్‌లు ఒకదానిపై మరొకటి ఆధారపడతాయి; Python కోసం,
జాబితా, ఇన్వొకేషన్ స్నిపెట్‌లను అనుసంధానించిన `async with`
బ్లాక్‌లో, అది ముగిసేలోపు ఉంచండి. లింక్ చేసిన పరిష్కారాల్లో పూర్తి ఫైళ్లు ఉన్నాయి.

### -1- లైబ్రరీలను దిగుమతి చేసుకోండి

క్లయింట్, ట్రాన్స్‌పోర్ట్ లైబ్రరీలను దిగుమతి చేసుకోండి. **stdio**, ఉపయోగించినప్పుడు, క్లయింట్ ఒక
లోకల్ సర్వర్‌ను ప్రారంభించి, దాని ప్రామాణిక ఇన్‌పుట్, అవుట్‌పుట్ ద్వారా సందేశాలను మార్పిడి చేస్తుంది.
వేరే చోట హోస్ట్ చేసిన సర్వర్ కోసం, చూడండి
[Streamable HTTP](../06-http-streaming/README.md). పాత HTTP+SSE
ట్రాన్స్‌పోర్ట్ నిలిపివేయబడింది; కొత్త అమలుల కోసం దాన్ని ఉపయోగించవద్దు.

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

Java కోసం, మునుపటి వ్యాయామంలోని MCP serverకు అనుసంధానమయ్యే క్లయింట్‌ను సృష్టిస్తారు. అదే Java Spring Boot ప్రాజెక్ట్ నిర్మాణాన్ని ఉపయోగించి [MCP Serverతో ప్రారంభించడం](../../../../03-GettingStarted/01-first-server/solution/java)నుంచి, కొత్త Java క్లాస్‌కు ఇలా పేరు పెట్టండి `SDKClient` ఫోల్డర్‌లో `src/main/java/com/microsoft/mcp/sample/client/` మరియు కింది దిగుమతులను జోడించండి:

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

ఆ తర్వాత, మీ క్లయింట్ కోడ్‌లో అవసరమైన లైబ్రరీలను దిగుమతి చేసుకోవచ్చు.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

ఇప్పుడు ఇన్‌స్టాన్షియేషన్‌కు వెళ్దాం.

### -2- క్లయింట్, ట్రాన్స్‌పోర్ట్‌ను ఇన్‌స్టాన్షియేట్ చేయడం

మనం ట్రాన్స్‌పోర్ట్‌కు, క్లయింట్‌కు ఒక్కొక్క ఇన్‌స్టాన్స్‌ను సృష్టించాలి:

#### TypeScript

రివిజన్‌ను స్పష్టంగా స్థిరపరచండి. `connect()` నిర్వహిస్తుంది `server/discover`; ఈ వెర్షన్‌ను అందించని సర్వర్, నిశ్శబ్దంగా పాత వెర్షన్‌కు తగ్గకుండా విఫలమవుతుంది.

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
`main` క్లయింట్‌ను అనుసంధానించి, డిస్కవరీ అభ్యర్థనను పంపి, ప్రతిస్పందనను ధృవీకరిస్తుంది,
అలాగే సర్వర్ ప్రకటించిన సామర్థ్యాలను స్వీకరిస్తుంది. ఎంట్రీ పాయింట్ నడుస్తుంది `main`
తో `asyncio.run`.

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

పైనున్న కోడ్‌లో మనం చేసినవి:

- అవసరమైన లైబ్రరీలను దిగుమతి చేసుకున్నాం.
- stdio ట్రాన్స్‌పోర్ట్‌ను సృష్టించి, క్లయింట్‌ను రూపొందించాం `mcpClient`. MCP Serverలోని ఫీచర్‌లను జాబితా చేయడానికి, ప్రారంభించడానికి ఈ క్లయింట్‌ను ఉపయోగిస్తాం.

ఈ ఆర్గ్యుమెంట్ కంపైల్ చేసిన సర్వర్ DLLను సూచిస్తుంది. ఈ క్లయింట్‌ను నడిపే ముందు పక్కనే ఉన్న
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

పైనున్న కోడ్‌లో మనం చేసినవి:

- Streamable HTTP ట్రాన్స్‌పోర్ట్‌ను సెటప్ చేసే మెయిన్ మెథడ్‌ను సృష్టించాం; అది ఈ చిరునామాను సూచిస్తుంది `http://localhost:8080`; ఇది సర్వర్ డిఫాల్ట్ MCP ఎండ్‌పాయింట్‌తో కమ్యూనికేట్ చేస్తుంది, `/mcp`.
- ట్రాన్స్‌పోర్ట్‌ను కన్స్ట్రక్టర్ పరామీటర్‌గా తీసుకునే క్లయింట్ క్లాస్‌ను సృష్టించాం.
- అధికారిక SDKలోని `io.modelcontextprotocol.modern` ప్యాకేజీ నుంచి సింక్రోనస్ క్లయింట్‌ను సృష్టించి, డిస్కవరీ చేయండి `2026-07-28`.
- ఉపయోగించండి `HttpClientMcpTransport` ప్రతి అభ్యర్థనకు Streamable HTTP కోసం; పాత ఇనిషియలైజేషన్ లేదా ప్రోటోకాల్ సెషన్‌లు అవసరం లేదు.

#### Rust

చెక్‌ఇన్ చేసిన Rust క్లయింట్ సర్వర్‌ను ఇక్కడి నుంచి ప్రారంభిస్తుంది `03-GettingStarted/01-first-server/solution/rust`. ఇది డిస్కవరీ కోసం `2026-07-28` ను మాత్రమే ప్రాధాన్య వెర్షన్‌గా ఉపయోగిస్తుంది.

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

ఇప్పుడు ప్రోగ్రామ్‌ను నడిపినప్పుడు అనుసంధానమయ్యే క్లయింట్ మన దగ్గర ఉంది. అయితే ఇది నిజంగా ఫీచర్‌లను జాబితా చేయదు, కాబట్టి ఇప్పుడు అది చేద్దాం:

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

ఇక్కడ అందుబాటులో ఉన్న వనరులు, `list_resources()` టూల్స్, `list_tools` జాబితా చేసి వాటిని ముద్రిస్తాం.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

సర్వర్‌లోని టూల్స్‌ను ఎలా జాబితా చేయవచ్చో పైన ఒక ఉదాహరణ ఉంది. ఆ తర్వాత ప్రతి టూల్ పేరును ముద్రిస్తాం.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

పైనున్న కోడ్‌లో మనం చేసినవి:

- కాల్ చేశాం `client.tools().list()` సర్వర్ టూల్స్‌ను పొందడానికి.
- అందుకున్నాం ఒక `ListToolsResult` అందులో పేర్లు, వివరణలు, ఇన్‌పుట్ స్కీమాలతో సహా అన్ని టూల్స్ గురించిన సమాచారం ఉంటుంది.

ప్రోటోకాల్‌లో ఇకపై నిర్వచించబడదు `ping`. వెర్షన్ మద్దతు లేదా సామర్థ్యాలను తనిఖీ చేయాల్సి వస్తే, కాల్ చేయండి `server/discover`.

బాగుంది, ఇప్పుడు అన్ని ఫీచర్‌లను పొందాం. మరి వాటిని ఎప్పుడు ఉపయోగిస్తాం? ఈ క్లయింట్ చాలా సరళమైనది; అంటే, ఫీచర్‌లు కావాల్సినప్పుడు మనమే స్పష్టంగా కాల్ చేయాలి. తదుపరి అధ్యాయంలో, తనకంటూ ఒక పెద్ద భాషా నమూనా (LLM) అందుబాటులో ఉండే మరింత అధునాతన క్లయింట్‌ను సృష్టిస్తాం. ప్రస్తుతానికి, సర్వర్‌లోని ఫీచర్‌లను ఎలా ప్రారంభించాలో చూద్దాం:

#### Rust

ఫంక్షన్‌లో, `main` క్లయింట్‌ను అనుసంధానించిన తర్వాత, సర్వర్ సమాచారాన్ని చదివి దాని ఫీచర్‌లలో కొన్నింటిని జాబితా చేయండి. ఎలాంటి `initialize` హ్యాండ్‌షేక్ ఉండదు; ప్రతి అభ్యర్థనలో దాని స్వంత ప్రోటోకాల్ మెటాడేటా ఉంటుంది.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- ఫీచర్‌లను ప్రారంభించడం

ఫీచర్‌లను ప్రారంభించడానికి, సరైన ఆర్గ్యుమెంట్‌లను పేర్కొన్నామని, కొన్ని సందర్భాల్లో మనం ప్రారంభించదలచిన దాని పేరును ఇచ్చామని నిర్ధారించుకోవాలి.

#### TypeScript

గ్రీటింగ్‌ను చదివి, రివ్యూ ప్రాంప్ట్‌ను పొందండి, కూడికను కాల్ చేయండి:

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

పైనున్న కోడ్‌లో మనం చేసినవి:

- అనే వనరును కాల్ చేశాం `greeting` ఉపయోగించి `read_resource`.
- అనే టూల్‌ను ప్రారంభించాం `add` ఉపయోగించి `call_tool`.

#### .NET

1. టూల్‌ను కాల్ చేయడానికి కొంత కోడ్‌ను జోడిద్దాం:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ఫలితాన్ని ముద్రించడానికి, దాన్ని నిర్వహించే కోడ్ ఇక్కడ ఉంది:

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

పైనున్న కోడ్‌లో మనం చేసినవి:

- ఆధునిక SDKలోని `client.tool(...).arguments(...).call()` బిల్డర్‌ను ఉపయోగించి కాలిక్యులేటర్ టూల్స్‌ను కాల్ చేశాం.
- ప్రతి టూల్ కాల్ టూల్ పేరును, ఆ టూల్‌కు అవసరమైన ఆర్గ్యుమెంట్‌ల `Map` ను నిర్దేశిస్తుంది.
- సర్వర్ టూల్స్ నిర్దిష్ట పరామీటర్ పేర్లను ఆశిస్తాయి (గణిత కార్యకలాపాల కోసం "a", "b" వంటివి).
- ఫలితాలు `CallToolResult` సర్వర్ నుంచి వచ్చిన ప్రతిస్పందనను కలిగిన ఆబ్జెక్టులుగా తిరిగి వస్తాయి.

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

### -5- క్లయింట్‌ను నడపడం

క్లయింట్‌ను నడపడానికి, టెర్మినల్‌లో కింది ఆదేశాన్ని టైప్ చేయండి:

#### TypeScript

నుంచి `solution/typescript`, నడపండి:

```sh
npm ci
npm run build
npm run client
```

క్లయింట్ పక్కనే ఉన్న దాని `build/index.js` సర్వర్‌ను ప్రారంభిస్తుంది; ప్రత్యేక సర్వర్ టెర్మినల్ అవసరం లేదు.

#### Python

నుంచి `solution/python`, దాని
[సెటప్ సూచనలను](./solution/python/README.md)అనుసరించి, ఆపై నడపండి:

```sh
python client.py
```

#### .NET

పక్కనే ఉన్న [సర్వర్ ప్రాజెక్ట్‌ను](./solution/server/README.md)బిల్డ్ చేసి, ఆపై నడపండి
క్లయింట్‌ను ఇక్కడి నుంచి `solution/dotnet`:

```sh
dotnet run
```

#### Java

ముందుగా, మీ MCP server ఈ చిరునామాలో నడుస్తోందని నిర్ధారించుకోండి `http://localhost:8080`. ఆపై క్లయింట్‌ను నడపండి:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

లేదా, సొల్యూషన్ ఫోల్డర్‌లో అందించిన పూర్తి క్లయింట్ ప్రాజెక్ట్‌ను నడపవచ్చు `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

నుంచి `solution/rust`,
[Rust సెటప్ గైడ్‌ను](./solution/rust/README.md)అనుసరించి, ఆపై నడపండి:

```bash
cargo fmt
cargo run
```

## అసైన్‌మెంట్

ఈ అసైన్‌మెంట్‌లో, క్లయింట్‌ను సృష్టించడం గురించి నేర్చుకున్నదాన్ని ఉపయోగించి మీ స్వంత క్లయింట్‌ను సృష్టిస్తారు.

మీ క్లయింట్ కోడ్ ద్వారా కాల్ చేయగల సర్వర్ ఇక్కడ ఉంది. దానికి మరిన్ని ఫీచర్‌లను జోడించి మరింత ఆసక్తికరంగా చేయగలరో చూడండి.

### TypeScript

అసైన్‌మెంట్ కోసం ఈ ప్రస్తుత సర్వర్‌ను ఉపయోగించండి. మరో టూల్‌ను జోడించి, ఆపై స్థిరపరిచిన క్లయింట్‌ను విస్తరించి దాన్ని కాల్ చేయండి:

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

జోడించడం గురించి అధికారిక ఉదాహరణలను చూడండి [ప్రాంప్ట్‌లు](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) మరియు [వనరులు](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

అలాగే, ఎలా ప్రారంభించాలో ఈ లింక్‌ను చూడండి [ప్రాంప్ట్‌లు, వనరులు](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

లోని [మునుపటి విభాగంలో](../../../../03-GettingStarted/01-first-server), Rustతో సరళమైన MCP సర్వర్‌ను ఎలా సృష్టించాలో నేర్చుకున్నారు. దాన్నే కొనసాగించి అభివృద్ధి చేయవచ్చు లేదా Rust ఆధారిత మరిన్ని MCP సర్వర్ ఉదాహరణల కోసం ఈ లింక్‌ను చూడవచ్చు: [MCP Server ఉదాహరణలు](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## పరిష్కారం

ఈ **సొల్యూషన్ ఫోల్డర్‌లో** భాషల వారీగా క్లయింట్లు ఉన్నాయి. కొన్ని లోకల్ సర్వర్‌ను
ప్రారంభిస్తాయి; Java క్లయింట్ మాత్రం విడిగా నడుస్తున్న సర్వర్‌కు అనుసంధానమవుతుంది.
సామర్థ్యాలు, సెటప్ భిన్నంగా ఉంటాయి; మీ భాషకు సంబంధించిన READMEను అనుసరించండి.

### 📁 సొల్యూషన్ నిర్మాణం

లోని [సొల్యూషన్ సూచికలో](./solution/README.md)ఒక భాషను ఎంచుకోండి. ప్రతి సొల్యూషన్‌కు
దాని స్వంత ప్రాజెక్ట్ ఫైళ్లు, సెటప్ గైడ్ ఉంటాయి. ఈ `solution/server` డైరెక్టరీలో
అదనపు .NET సర్వర్ ఉంది.

### 🚀 ప్రతి సొల్యూషన్‌లో ఏముంటుంది

ప్రతి భాషా సొల్యూషన్‌లో ప్రాజెక్ట్ లేదా స్క్రిప్ట్, README ఉంటాయి
వాటిలో సెటప్, నడిపే సూచనలు ఉంటాయి.

### 📖 సొల్యూషన్‌లను ఉపయోగించడం

డిపెండెన్సీలను ఇన్‌స్టాల్ చేయడానికి, బిల్డ్ చేసి నడపడానికి ఎంచుకున్న భాషకు సంబంధించిన READMEను అనుసరించండి
క్లయింట్‌ను. **TypeScript ఉదాహరణ అవుట్‌పుట్‌లో** ప్రాంప్ట్ ఆబ్జెక్ట్, గ్రీటింగ్ ఉంటాయి
టెంప్లేట్, వనరు యొక్క టెక్స్ట్, అలాగే టూల్ ఫలితం. ఉదాహరణకు:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

పూర్తి డాక్యుమెంటేషన్ మరియు దశలవారీ సూచనల కోసం, చూడండి: **[📖 సొల్యూషన్ డాక్యుమెంటేషన్](./solution/README.md)**

## 🎯 పూర్తి ఉదాహరణలు

ఈ స్వతంత్ర ఉదాహరణలు విభిన్న క్లయింట్ కార్యకలాపాలను వివరిస్తాయి. ఇవి
అన్నీ ఒకే ఫీచర్లను అమలు చేయవు లేదా ఒకే ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించవు.

### అందుబాటులో ఉన్న పూర్తి ఉదాహరణలు

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTPను ఉపయోగించే Java క్లయింట్ |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | stdio ట్రాన్స్‌పోర్ట్‌తో పాటు సర్వర్‌ను ఆటోమేటిక్‌గా ప్రారంభించే# పూర్తి C క్లయింట్ |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | టూల్స్, వనరు, ప్రాంప్ట్‌ను ప్రదర్శించే TypeScript క్లయింట్ |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | అందుబాటులో ఉన్న ప్రతి టూల్‌ను జాబితా చేయడానికి పేజినేషన్ కర్సర్‌లను అనుసరించే అసింక్ Python క్లయింట్ |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | అసింక్ కార్యకలాపాల కోసం Tokioను ఉపయోగించే ప్రస్తుత Rust క్లయింట్ |

**దీని స్థానంలో ఏమి వచ్చింది:** డూప్లికేట్ Rust జాబితాను తొలగించారు, ఎందుకంటే అది
పాత లైఫ్‌సైకిల్‌ను, ఉనికిలో లేని పక్క సర్వర్ పాత్‌ను ఉపయోగించింది. అమలు చేయగల
[Rust సొల్యూషన్](./solution/rust/README.md)ను ఉపయోగించండి; ఇది ఆధునిక డిస్కవరీని ఎంచుకుంటుంది.
తొలగించిన హ్యాండ్‌షేక్ గురించి [2026-07-28 చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
చూడండి.

### పూర్తి ఉదాహరణలతో ప్రారంభించడం

1. **మీకు నచ్చిన భాషను ఎంచుకోండి** పై పట్టిక నుంచి
2. **పూర్తి ఉదాహరణ ఫైల్‌ను పరిశీలించండి** పూర్తి అమలును అర్థం చేసుకోవడానికి
3. **ఉదాహరణను అమలు చేయండి** దీన్ని ఉపయోగించి [`complete_examples.md`](./complete_examples.md)
   లేదా Rust సొల్యూషన్ మార్గదర్శకాన్ని అనుసరించి
4. **సవరించి విస్తరించండి** మీ నిర్దిష్ట వినియోగ సందర్భానికి అనుగుణంగా ఉదాహరణను

ఈ ఉదాహరణలను అమలు చేయడం, అనుకూలీకరించడం గురించి వివరమైన డాక్యుమెంటేషన్ కోసం, చూడండి: **[📖 పూర్తి ఉదాహరణల డాక్యుమెంటేషన్](./complete_examples.md)**

### 💡 సొల్యూషన్ మరియు పూర్తి ఉదాహరణల మధ్య తేడా

| **సొల్యూషన్ ఫోల్డర్** | **పూర్తి ఉదాహరణలు** |
|--------------------|--------------------- |
| బిల్డ్ ఫైళ్లతో కూడిన పూర్తి ప్రాజెక్ట్ నిర్మాణం | ఒకే ఫైల్‌లోని అమలులు |
| డిపెండెన్సీలతో వెంటనే అమలు చేయడానికి సిద్ధంగా ఉంటాయి | నిర్దిష్ట అంశాలపై దృష్టి పెట్టిన కోడ్ ఉదాహరణలు |
| భాషా-నిర్దిష్ట ప్రాజెక్ట్ | అభ్యాసానికి సూచన |
| భాషా-నిర్దిష్ట టూలింగ్ | భాషల మధ్య పోలిక |

రెండు విధానాలూ ఉపయోగకరమైనవే — **పూర్తి ప్రాజెక్ట్‌ల కోసం** ను, **నేర్చుకోవడానికి మరియు సూచన కోసం** ను ఉపయోగించండి.

## ముఖ్యాంశాలు

క్లయింట్‌ల గురించి ఈ అధ్యాయంలోని ముఖ్యాంశాలు ఇవి:

- సర్వర్‌లోని ఫీచర్లను కనుగొనడానికి, వాటిని ఉపయోగించడానికి వీటిని ఉపయోగించవచ్చు.
- క్లయింట్ ప్రారంభమవుతున్నప్పుడు సర్వర్‌ను ప్రారంభించవచ్చు (ఈ అధ్యాయంలో చూపినట్లుగా) అయితే క్లయింట్‌లు ఇప్పటికే నడుస్తున్న సర్వర్‌లకూ కనెక్ట్ కావచ్చు.
- మునుపటి అధ్యాయంలో వివరించిన Inspector వంటి ప్రత్యామ్నాయాలతో పాటు, సర్వర్ సామర్థ్యాలను పరీక్షించడానికి ఇది గొప్ప మార్గం.

## మీ అవగాహనను పరీక్షించుకోండి

టూల్‌ను పిలిచే ముందు టూల్‌లను ఎందుకు జాబితా చేయాలి? ఆ జాబితా క్లయింట్‌కు ఏ టూల్స్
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

- తర్వాత: [LLMతో క్లయింట్‌ను రూపొందించడం](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->