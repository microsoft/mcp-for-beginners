# LLMతో క్లయింట్‌ను సృష్టించడం

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **అంచనా సమయం:** సెటప్ మినహా 45–90 నిమిషాలు
మరియు సేవను ఏర్పాటు చేయడం. **ముందస్తు అవసరం:** [క్లయింట్‌ను సృష్టించండి](../02-client/README.md).
కొన్ని ఉదాహరణలకు బాహ్య మోడల్ సేవ మరియు ఆధారాలు అవసరం.

**పాఠ్య క్రమం:** [మునుపటిది: క్లయింట్‌ను సృష్టించండి](../02-client/README.md) |
[తదుపరిది: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java క్లయింట్ ఉదాహరణలు Streamable HTTP ద్వారా కనెక్ట్ అవుతాయి
> `http://127.0.0.1:8080/mcp`. Java calculator server MCPను చర్చిస్తుంది
> `2026-07-28` లెగసీ fallback లేకుండా ఆధునిక discovery ద్వారా.

ఇప్పటివరకు, మీరు ఒక serverను మరియు దానికి నేరుగా కాల్ చేసే clientను సృష్టించారు. ఈ
పాఠంలో, మీరు clientకు పెద్ద భాషా నమూనాను (LLM) జోడిస్తారు. ఆ మోడల్
సహజ భాషలోని అభ్యర్థనను అర్థం చేసుకుని MCP toolను సూచించగలదు; ఆపై client
ఆ tool కాల్‌ను serverకు పంపుతుంది. ప్రభావాలు కలిగించే చర్యలకు అనుమతించే ముందు
tool కాల్‌లను సమీక్షించండి. Python, TypeScript, .NET, Java మరియు Rust
పరిష్కారాలు అనుమతి అడుగుతాయి. ఈ అభ్యాసం కోసం విశ్వసనీయమైన, హాని కలిగించని toolsనే ఉపయోగించండి.
క్రింద ఉన్న బోధనా భాగాలన్నింటిలో ఈ అనుమతి తనిఖీలు ఉండవు; రక్షణలేని భాగాన్ని నకలు చేయకుండా
లింక్ చేసిన పూర్తి పరిష్కారాలను ఉపయోగించండి.
ప్రాంప్ట్‌లు, tool నిర్వచనాలు, అలాగే కొన్ని ఉదాహరణల్లో tool ఫలితాలు కూడా
మోడల్ ప్రొవైడర్‌కు పంపబడతాయి. సున్నితమైన డేటాను ఉపయోగించవద్దు; దాని నిబంధనలు, ఖర్చులను తనిఖీ చేయండి.

## సారాంశం

క్లయింట్ server toolsను మోడల్‌కు ఎలా అందిస్తుందో, సూచించిన
tool కాల్‌ను ఎలా నిర్వహిస్తుందో తెలుసుకోండి.

## అభ్యాస లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- LLMతో క్లయింట్‌ను సృష్టించడం.
- LLMను ఉపయోగించి MCP serverతో సజావుగా పరస్పర చర్య చేయడం.
- క్లయింట్ వైపు తుది వినియోగదారుకు మెరుగైన అనుభవాన్ని అందించడం.

## విధానం

క్లయింట్ serverతో ఇలా పరస్పర చర్య చేస్తుంది:

1. serverకు కనెక్ట్ అయి, దాని tools మరియు వాటి ఇన్‌పుట్ schemasను జాబితా చేయండి.
1. వినియోగదారు అభ్యర్థనను, tool నిర్వచనాలను మోడల్‌కు పంపండి.
1. మోడల్ tool కాల్‌ను సూచిస్తే, ఆ కాల్‌ను serverకు పంపండి.
1. server తిరిగి ఇచ్చిన ఫలితాన్ని పరిశీలించండి.

## అభ్యాసం: LLMతో క్లయింట్‌ను సృష్టించడం

ఈ అభ్యాసంలో, మా క్లయింట్‌కు LLMను జోడించడం నేర్చుకుంటాం.
ఒక భాషను ఎంచుకుని, dependencies, ఆదేశాలు, ఆశించాల్సిన ప్రవర్తన,
సమస్య పరిష్కార సూచనల కోసం దానికి లింక్ చేసిన పరిష్కార మార్గదర్శిని అనుసరించండి. కోడ్ భాగాలు
ప్రతి దశను వివరిస్తాయి; అవన్నీ స్వతంత్రంగా నడిచే ప్రోగ్రామ్‌లు కావు.

### మీ మోడల్ ప్రొవైడర్‌ను కాన్ఫిగర్ చేయండి

TypeScript, .NET మరియు Rust ఉదాహరణలు Microsoft Foundryను ఉపయోగిస్తాయి.
[Python ఉదాహరణ](./solution/python/README.md) OpenAI-compatible
ప్రొవైడర్‌ను ఉపయోగిస్తుంది; క్రింది Java ఉదాహరణ MiniMaxను ఉపయోగిస్తుంది. మీరు ఎంచుకున్న భాషకు అవసరమైన
ప్రొవైడర్‌ను మాత్రమే కాన్ఫిగర్ చేయండి.

TypeScript, .NET లేదా Rust కోసం Microsoft Foundry resourceను సృష్టించి,
ఇలాంటి క్రియాశీల మోడల్‌ను deploy చేయండి `gpt-5.1`, ఆపై ఈ environment variablesను సెట్ చేయండి:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API కాల్‌లలో deployment పేరును ఉపయోగించండి. ఇది అంతర్లీన మోడల్
పేరుకు భిన్నంగా ఉండవచ్చు. ఎంచుకునే ముందు
[Microsoft Foundry model retirement scheduleను](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
సమీక్షించండి.

GitHub Models 2026 జూలై 30న నిలిపివేయబడింది.

### -1- Serverకు కనెక్ట్ అవ్వండి

ముందుగా మన clientను సృష్టిద్దాం:

#### TypeScript

దీనిని ఉపయోగించండి [నడపగల TypeScript పరిష్కారం](solution/typescript/README.md) Node.js 26.14.0తో. ఇది ఉపయోగించేది `@modelcontextprotocol/client@2.4.0` మరియు ఆధునిక discoveryని ఖచ్చితంగా నిర్దేశిస్తుంది:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

దీనిని ఉపయోగించండి [Python పరిష్కార మార్గదర్శిని](./solution/python/README.md) ఇన్‌స్టాల్ చేయడానికి
dependenciesను, providerను కాన్ఫిగర్ చేసి, పూర్తి clientను నడపండి.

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

మునుపటి కోడ్‌లో మనం:

- MCP కోసం అవసరమైన librariesను దిగుమతి చేసుకున్నాం
- ఒక clientను సృష్టించాం

#### .NET

దీనిని ఉపయోగించండి [.NET పరిష్కార మార్గదర్శిని](./solution/dotnet/README.md) దీన్ని build చేయడానికి
ఉదాహరణను నడిపే ముందు server మరియు client.

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

లో వివరించిన ప్రకారం calculator serverను ప్రారంభించండి
[Java పరిష్కార మార్గదర్శిని](./solution/java/README.md).

ముందుగా, మీ `pom.xml` ఫైల్‌కు LangChain4j dependenciesను జోడించాలి. MCP integration మరియు OpenAI-compatible MiniMax APIని ప్రారంభించడానికి ఈ dependenciesను జోడించండి:

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

మీ MiniMax API keyను, అవసరమైతే endpoint మరియు modelను సెట్ చేయండి.
డిఫాల్ట్ model `MiniMax-M3.1-Flash`; ఇతర `MiniMax-M3` ప్రస్తుత model కోసం
స్పష్టంగా పేర్కొన్న లెగసీ లేదా అనుకూల `MINIMAX_MODEL_ID` విలువలు మార్పులేకుండా పంపబడతాయి
మీ endpointపై లభ్యత ఆధారపడి ఉంటుంది. ఒకవేళ `OPENAI_BASE_URL`
సెట్ చేయకపోతే, `MINIMAX_REGION` మద్దతు ఇస్తుంది `global_en` మరియు `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

బదులుగా ప్రాంతం ఆధారంగా endpointను ఎంచుకోవాలంటే, దీన్ని వదిలేయండి `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

తర్వాత మీ Java client classను సృష్టించండి:

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

మునుపటి కోడ్‌లో మనం:

- **LangChain4j dependenciesను జోడించాం**: MCP integration మరియు OpenAI-compatible MiniMax API కోసం అవసరం
- **LangChain4j librariesను దిగుమతి చేసుకున్నాం**: MCP integration మరియు OpenAI chat model కార్యాచరణ కోసం
- **ఒకదాన్ని సృష్టించాం `ChatModel`**: మీ MiniMax API key, endpoint, మద్దతు ఉన్న model IDతో MiniMaxను ఉపయోగించేలా కాన్ఫిగర్ చేశాం
- **HTTP transportను సెటప్ చేశాం**: ఈ చిరునామాలోని MCP serverకు కనెక్ట్ అవ్వండి `http://127.0.0.1:8080/mcp` Streamable HTTPను ఉపయోగించి.
- **MCP clientను సృష్టించాం**: అది serverతో సమాచార మార్పిడిని నిర్వహిస్తుంది
- **LangChain4j అంతర్నిర్మిత MCP మద్దతును ఉపయోగించాం**: ఇది LLMలు మరియు MCP serverల మధ్య integrationను సులభతరం చేస్తుంది

#### Rust

రిపాజిటరీలో ఉన్న [Rust పరిష్కారం](./solution/rust/README.md) దీనిని ప్రారంభిస్తుంది
[మొదటి-server Rust నమూనాను](../01-first-server/solution/rust/README.md) child processగా. దాని ప్రాజెక్ట్‌లో ఇప్పటికే ఈ dependencies ఉన్నాయి:
ఈ child processగా. దాని ప్రాజెక్ట్‌లో ఇప్పటికే ఈ dependencies ఉన్నాయి:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI కోసం అధికారిక Rust library లేదు; అయితే, `async-openai` crate [సമൂഹం నిర్వహించే library](https://docs.rs/async-openai/latest/async_openai/) సാധാരണയായി ఉపయోగించబడుతుంది.

திறக்கவும் `src/main.rs` ఫైల్‌ను తెరిచి, దాని உள்ளடக்கాన్ని பின்வரும் குறியீட்டால் மாற்றండి:

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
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

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

ఈ కోడ్ MCP serverకు మరియు LLM పరస్పర చర్యల కోసం
Microsoft Foundry model deploymentకు కనెక్ట్ అయ్యే Rust applicationను సెటప్ చేస్తుంది.

> [!IMPORTANT]
> సెట్ చేయండి `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, మరియు
> `AZURE_OPENAI_DEPLOYMENT` applicationను నడిపే ముందు.

బాగుంది, తర్వాతి దశగా server సామర్థ్యాలను జాబితా చేద్దాం.

### -2- Server సామర్థ్యాలను జాబితా చేయండి

ఇప్పుడు serverకు కనెక్ట్ అయి, దాని సామర్థ్యాలను అడుగుదాం:

#### Typescript

పూర్తి tool schemasను పొందండి. వాటి `properties` ను మాత్రమే మోడల్‌కు పంపవద్దు:

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

మనం జోడించినది ఇదే:

- resources మరియు toolsను జాబితా చేసి, వాటిని ముద్రించాం. tools కోసం, మేము ఇంకా జాబితా చేసేది `input_schema` (MCP protocolలో tool యొక్క `inputSchema` ను; దీన్ని తర్వాత ఉపయోగిస్తాం.) మరియు దీన్ని తర్వాత ఉపయోగిస్తాం.

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

మునుపటి కోడ్‌లో మనం:

- MCP Serverలో అందుబాటులో ఉన్న toolsను జాబితా చేశాం
- ప్రతి toolకు పేరు, వివరణ, దాని schemaను జాబితా చేశాం. toolsను పిలవడానికి కొద్దిసేపట్లో schemaను ఉపయోగిస్తాం.

#### Java

ఈ బోధనా భాగం అనుమతి అడగదు.
[Java పరిష్కారం](./solution/java/README.md) ప్రొవైడర్‌ను చుట్టి, అమలు చేయడానికి ముందు
మోడల్ సూచించిన toolకు అనుమతి తప్పనిసరి చేస్తుంది.

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

మునుపటి కోడ్‌లో మనం:

- ఒకదాన్ని సృష్టించాం `McpToolProvider` ఇది MCP serverలోని అన్ని toolsను స్వయంచాలకంగా కనుగొని నమోదు చేస్తుంది
- MCP tool schemas మరియు LangChain4j tool format మధ్య మార్పిడిని tool provider అంతర్గతంగా నిర్వహిస్తుంది
- ఈ విధానం చేతితో toolలను జాబితా చేసి, మార్చే ప్రక్రియను దాచిపెడుతుంది

#### Rust

MCP server నుంచి toolsను పొందడానికి `list_tools` methodను ఉపయోగిస్తారు. మీ `main` functionలో, MCP clientను సెటప్ చేసిన తర్వాత, ఈ కోడ్‌ను జోడించండి:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Server సామర్థ్యాలను LLM toolsగా మార్చండి

Server సామర్థ్యాలను జాబితా చేసిన తర్వాతి దశ, వాటిని LLM అర్థం చేసుకునే ఆకృతికి మార్చడం. ఇలా చేసిన తర్వాత, ఈ సామర్థ్యాలను మా LLMకు toolsగా అందించవచ్చు.

#### TypeScript

పూర్తి MCP `inputSchema` ను model function యొక్క `parameters`గా పంపండి. అలాగే `type`, `properties`, `required`మరియు లోపలివరకు ఉన్న అన్ని constraintsను అలాగే ఉంచండి:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. ముందుగా, ఈ converter functionను సృష్టిద్దాం

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    పై functionలో `convert_to_llm_tools` MCP tool ప్రతిస్పందనను LLM అర్థం చేసుకోగల ఆకృతికి మారుస్తాం.

2. ఇప్పుడు ఈ functionను ఉపయోగించేలా మా client codeను ఇలా నవీకరిద్దాం:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ఇక్కడ, మేము కాల్‌ను జోడిస్తున్నాం `convert_to_llm_tool` MCP tool ప్రతిస్పందనను, తర్వాత LLMకు అందించగలిగే దానిగా మార్చడానికి.

#### .NET

1. MCP tool ప్రతిస్పందనను LLM అర్థం చేసుకోగలిగే దానిగా మార్చే కోడ్‌ను జోడిద్దాం

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

మునుపటి కోడ్‌లో మనం:

- ఒక functionను సృష్టించాం `ConvertFrom` ఇది పేరు, వివరణ, ఇన్‌పుట్ schemaలను తీసుకుంటుంది.
- OpenAI `ChatTool` ను MCP tool యొక్క JSON schema నుంచి సృష్టించాం.

2. పై functionను ఉపయోగించుకునేలా ఇప్పటికే ఉన్న కోడ్‌ను ఎలా నవీకరించాలో చూద్దాం:

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

మునుపటి కోడ్‌లో మనం:

- MCP tool ప్రతిస్పందనను LLM toolగా మార్చేలా functionను నవీకరించండి. జోడించిన కోడ్‌ను పరిశీలిద్దాం:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

పూర్తి `Tool.JsonSchema` ను పంపండి `ConvertFrom`, వీటితో సహా `type`, `properties`, మరియు `required`. కేవలం `properties` ను పంపితే validation constraints కోల్పోతాయి. స్థానిక model fixture ఈ పూర్తి schemaను ధృవీకరిస్తుంది.

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

మునుపటి కోడ్‌లో మనం:

- ఒక సరళమైన `Bot` సహజ భాష పరస్పర చర్యల కోసం interfaceను నిర్వచించాం
- LangChain4j యొక్క `AiServices` ను ఉపయోగించి LLMను MCP tool providerతో స్వయంచాలకంగా అనుసంధానించాం
- framework tool schema మార్పిడి మరియు function callingను అంతర్గతంగా స్వయంచాలకంగా నిర్వహిస్తుంది
- ఈ విధానం చేతితో toolలను మార్చాల్సిన అవసరాన్ని తొలగిస్తుంది - MCP toolsను LLMకు అనుకూలమైన ఆకృతికి మార్చే క్లిష్టత అంతా LangChain4j నిర్వహిస్తుంది

#### Rust

MCP tool ప్రతిస్పందనను LLM అర్థం చేసుకోగలిగే ఆకృతికి మార్చడానికి, tools జాబితాను ఫార్మాట్ చేసే helper functionను జోడిస్తాం. మీ `main.rs` ఫైల్‌లోని `main` function కింద ఈ క్రింది కోడ్‌ను జోడించండి. LLMకు అభ్యర్థనలు పంపేటప్పుడు దీన్ని పిలుస్తాం:

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

బాగుంది, వినియోగదారు అభ్యర్థనలను నిర్వహించేలా ఇంకా సెటప్ చేయలేదు; కాబట్టి తర్వాత దానిపై పని చేద్దాం.

### -4- వినియోగదారు ప్రాంప్ట్ అభ్యర్థనను నిర్వహించండి

కోడ్‌లోని ఈ భాగంలో, వినియోగదారు అభ్యర్థనలను నిర్వహిస్తాం.

#### TypeScript

ది [TypeScript పరిష్కారం](./solution/typescript/README.md) ధృవీకరించి, అనుమతి అడుగుతుంది
மாடல் வழங்கிய argumentsக்கு. கீழே உள்ள கற்பித்தல் பகுதி
toolsను స్వయంచాలకంగా పిలుస్తుంది; ప్రభావాలు కలిగించే toolsతో దీన్ని ఉపయోగించవద్దు. స్థానిక model fixture కోసం
`npm test` ను నడపండి; ప్రత్యక్ష Azure OpenAI కాల్‌లకు
ఆధారాలు అవసరం, ఆ పరీక్ష వాటిని కవర్ చేయదు.

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### Python

1. LLMను పిలవడానికి అవసరమైన importsను జోడిద్దాం

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. తర్వాత, LLMను పిలిచే functionను జోడిద్దాం. ఈ బోధనా భాగం
    కాల్‌లను స్వయంచాలకంగా అమలు చేస్తుంది;
    [Python పరిష్కారం](./solution/python/README.md) బదులుగా అనుమతి తప్పనిసరి చేస్తుంది.
    ఈ ఉదాహరణ ఉపయోగించేది
    క్రియాశీల `gpt-5.1` మోడల్. తనిఖీ చేయండి
    [Microsoft Foundry model retirement scheduleను](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    మీ అప్లికేషన్ కోసం మోడల్‌ను ఎంచుకునేటప్పుడు.

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    మునుపటి కోడ్‌లో మనం:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. చివరి దశ, ఇప్పుడు మన ప్రధాన కోడ్‌ను నవీకరిద్దాం:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    అంతే, అది చివరి దశ. పై కోడ్‌లో మనం:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

క్రింది బోధనా భాగాలు సూచించిన సాధనాలను అనుమతి లేకుండానే అమలు చేస్తాయి.
దీన్ని ఉపయోగించి [.NET పరిష్కారాన్ని](./solution/dotnet/README.md) సమీక్షించి ఆమోదించండి
అమలు చేయడానికి ముందు సాధనం పేరు మరియు ఆర్గ్యుమెంట్లను.

1. LLM ప్రాంప్ట్ అభ్యర్థనను ఎలా చేయాలో కొంత కోడ్ చూద్దాం:

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    మునుపటి కోడ్‌లో మనం:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. చివరి దశగా, ఒక ఫంక్షన్‌ను కాల్ చేయాలని LLM భావిస్తుందో లేదో చూద్దాం:

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    మునుపటి కోడ్‌లో మనం:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

పూర్తి కోడ్ ఇక్కడ ఉంది:

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

మునుపటి కోడ్‌లో మనం:

- MCP సర్వర్ సాధనాలతో పరస్పర చర్య చేయడానికి సరళమైన సహజ భాషా ప్రాంప్ట్‌లను ఉపయోగించాం
- LangChain4j ఫ్రేమ్‌వర్క్ స్వయంచాలకంగా వీటిని నిర్వహిస్తుంది:
  - అవసరమైనప్పుడు వినియోగదారు ప్రాంప్ట్‌లను సాధన కాల్‌లుగా మార్చడం
  - LLM నిర్ణయం ఆధారంగా తగిన MCP సాధనాలను కాల్ చేయడం
  - LLM మరియు MCP సర్వర్ మధ్య సంభాషణ ప్రవాహాన్ని నిర్వహించడం
- ఈ `bot.chat()` మెథడ్ సహజ భాషా ప్రతిస్పందనలను అందిస్తుంది; వాటిలో MCP సాధనం అమలుల ఫలితాలు కూడా ఉండవచ్చు
- ఈ విధానం వినియోగదారులకు సులభమైన అనుభవాన్ని అందిస్తుంది. అంతర్లీన MCP అమలు గురించి వారికి తెలియాల్సిన అవసరం ఉండదు

పూర్తి క్లయింట్ కోసం, ఇందులోని `Bot` ఇంటర్‌ఫేస్‌తో సహా, చూడండి
[Java పరిష్కార మార్గదర్శిని](./solution/java/README.md).

#### Rust

ఎక్కువ భాగం పని ఇక్కడే జరుగుతుంది. మొదట వినియోగదారు ప్రాంప్ట్‌తో LLM‌ను కాల్ చేసి, ఏవైనా సాధనాలను కాల్ చేయాల్సి ఉందో లేదో తెలుసుకోవడానికి ప్రతిస్పందనను ప్రాసెస్ చేస్తాం. అవసరమైతే, ఆ సాధనాలను కాల్ చేసి, ఇకపై సాధన కాల్‌లు అవసరం లేకుండా తుది ప్రతిస్పందన వచ్చే వరకు LLM‌తో సంభాషణను కొనసాగిస్తాం.

క్రింది బోధనా భాగం సూచించిన సాధనాలను అనుమతి లేకుండానే అమలు చేస్తుంది.
దీన్ని ఉపయోగించి [Rust పరిష్కారాన్ని](./solution/rust/README.md) సమీక్షించి ఆమోదించండి
అమలు చేయడానికి ముందు సాధనం పేరు మరియు ఆర్గ్యుమెంట్లను.

మనం LLM‌కు అనేకసార్లు కాల్ చేస్తాం, కాబట్టి LLM కాల్‌ను నిర్వహించే ఒక ఫంక్షన్‌ను నిర్వచిద్దాం. మీ `main.rs` ఫైల్‌కు

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

ఈ ఫంక్షన్ LLM క్లయింట్‌ను, సందేశాల జాబితాను (వినియోగదారు ప్రాంప్ట్‌తో సహా), MCP సర్వర్ నుంచి సాధనాలను తీసుకుని, అభ్యర్థనను LLM‌కు పంపుతుంది; ఆపై ప్రతిస్పందనను అందిస్తుంది.

LLM నుంచి వచ్చే ప్రతిస్పందనలో `choices`యొక్క శ్రేణి ఉంటుంది. వాటిలో ఏవైనా ఉన్నాయో లేదో తెలుసుకోవడానికి ఫలితాన్ని ప్రాసెస్ చేయాలి. `tool_calls` అవి ఉంటే, ఆర్గ్యుమెంట్లతో ఒక నిర్దిష్ట సాధనాన్ని కాల్ చేయాలని LLM కోరుతోందని మనకు తెలుస్తుంది. LLM ప్రతిస్పందనను నిర్వహించే ఫంక్షన్‌ను నిర్వచించడానికి మీ `main.rs` ఫైల్‌ దిగువన క్రింది కోడ్‌ను జోడించండి:

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

ఏవైనా `tool_calls` ఉంటే, అది సాధనానికి సంబంధించిన సమాచారాన్ని వెలికితీసి, సాధన అభ్యర్థనతో MCP సర్వర్‌ను కాల్ చేసి, ఫలితాలను సంభాషణ సందేశాలకు జోడిస్తుంది. ఆపై LLM‌తో సంభాషణను కొనసాగిస్తుంది; అసిస్టెంట్ ప్రతిస్పందన మరియు సాధన కాల్ ఫలితాలతో సందేశాలు నవీకరించబడతాయి.

MCP కాల్‌ల కోసం LLM అందించే సాధన కాల్ సమాచారాన్ని వెలికితీయడానికి, కాల్ చేయడానికి అవసరమైన ప్రతిదాన్ని సేకరించే మరో సహాయక ఫంక్షన్‌ను జోడిస్తాం. మీ `main.rs` ఫైల్‌ దిగువన క్రింది కోడ్‌ను జోడించండి:

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

అన్ని భాగాలు సిద్ధంగా ఉండటంతో, ఇప్పుడు ప్రారంభ వినియోగదారు ప్రాంప్ట్‌ను నిర్వహించి LLM‌ను కాల్ చేయవచ్చు. మీ `main` ఫంక్షన్‌లో క్రింది కోడ్‌ను చేర్చండి:

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

ఇది రెండు సంఖ్యల మొత్తాన్ని అడిగే ప్రారంభ వినియోగదారు ప్రాంప్ట్‌తో LLM‌ను ప్రశ్నించి, సాధన కాల్‌లను డైనమిక్‌గా నిర్వహించేందుకు ప్రతిస్పందనను ప్రాసెస్ చేస్తుంది.

చాలా బాగుంది, మీరు సాధించారు!

## అసైన్‌మెంట్

వ్యాయామంలోని కోడ్‌ను తీసుకుని, మరికొన్ని సాధనాలతో సర్వర్‌ను విస్తరించండి. ఆపై వ్యాయామంలో చేసినట్లుగా LLM‌తో క్లయింట్‌ను రూపొందించి, వివిధ ప్రాంప్ట్‌లతో పరీక్షించి మీ సర్వర్ సాధనాలన్నీ డైనమిక్‌గా కాల్ అవుతున్నాయో లేదో నిర్ధారించండి. ఈ విధంగా క్లయింట్‌ను నిర్మించడం వల్ల తుది వినియోగదారులకు అద్భుతమైన అనుభవం లభిస్తుంది. వారు ఖచ్చితమైన క్లయింట్ ఆదేశాలకు బదులుగా ప్రాంప్ట్‌లను ఉపయోగించగలరు, అలాగే MCP సర్వర్ కాల్ అవుతోందని కూడా తెలియకపోవచ్చు.

## పరిష్కారం

[పరిష్కారం](./solution/README.md)

## ముఖ్యాంశాలు

- మీ క్లయింట్‌కు LLM‌ను జోడించడం వల్ల వినియోగదారులు MCP సర్వర్‌లతో మెరుగ్గా పరస్పర చర్య చేయగలరు.
- MCP సర్వర్ ప్రతిస్పందనను LLM అర్థం చేసుకోగలిగే రూపంలోకి మార్చాలి.

## మీ అవగాహనను పరీక్షించుకోండి

మోడల్ MCP సాధనాన్ని నేరుగా అమలు చేస్తుందా? లేదు. క్లయింట్
మోడల్ ఎంచుకున్న సాధనాన్ని స్వీకరించి, సర్వర్‌ను కాల్ చేస్తుంది. కొన్ని క్లయింట్లు ఫలితాన్ని
మోడల్‌కు తిరిగి పంపుతాయి; TypeScript మరియు .NET ఉదాహరణలు దానికి బదులుగా దాన్ని ముద్రిస్తాయి.

## ఉదాహరణలు

- [Java కాలిక్యులేటర్](../samples/java/calculator/README.md)
- [.NET కాలిక్యులేటర్](../../../../03-GettingStarted/samples/csharp)
- [JavaScript కాలిక్యులేటర్](../samples/javascript/README.md)
- [TypeScript కాలిక్యులేటర్](../samples/typescript/README.md)
- [Python కాలిక్యులేటర్](../../../../03-GettingStarted/samples/python)
- [Rust కాలిక్యులేటర్](../../../../03-GettingStarted/samples/rust)

## అదనపు వనరులు

## తర్వాత ఏమిటి

- తర్వాత: [Visual Studio Code ఉపయోగించి సర్వర్‌ను వినియోగించడం](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->