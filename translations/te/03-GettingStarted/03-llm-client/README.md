# LLMతో క్లయింట్‌ను సృష్టించడం

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **అంచనా సమయం:** సెటప్ మినహా 45–90 నిమిషాలు
మరియు సేవను అందుబాటులోకి తీసుకురావడం. **ముందస్తు అవసరం:** [క్లయింట్‌ను సృష్టించండి](../02-client/README.md).
కొన్ని ఉదాహరణలకు బాహ్య మోడల్ సేవ మరియు ఆధారాలు అవసరం.

**అభ్యాస క్రమం:** [మునుపటి: క్లయింట్‌ను సృష్టించండి](../02-client/README.md) |
[తదుపరి: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java క్లయింట్ ఉదాహరణలు Streamable HTTP ద్వారా కనెక్ట్ అవుతాయి
> `http://127.0.0.1:8080/mcp`. Java calculator సర్వర్ MCPను చర్చల ద్వారా నిర్వహిస్తుంది
> `2026-07-28` ఆధునిక డిస్కవరీ ద్వారా, పాత పద్ధతికి తిరిగి వెళ్లకుండా.

ఇప్పటివరకు, మీరు సర్వర్‌ను మరియు దానికి నేరుగా కాల్ చేసే క్లయింట్‌ను సృష్టించారు. ఈ
పాఠంలో, మీరు క్లయింట్‌కు పెద్ద భాషా నమూనాను జోడిస్తారు (LLM) ను క్లయింట్‌కు జోడిస్తారు. ఆ మోడల్
సహజ భాషలోని అభ్యర్థనను అర్థం చేసుకుని MCP సాధనాన్ని సూచించగలదు; క్లయింట్
ఆ తర్వాత ఆ సాధన కాల్‌ను సర్వర్‌కు పంపుతుంది. దుష్ప్రభావాలు కలిగించే
ఆపరేషన్లను అనుమతించే ముందు సాధన కాల్‌లను సమీక్షించండి. Python, TypeScript, .NET, Java, Rust
పరిష్కారాలు అనుమతి కోరతాయి. ఈ అభ్యాసం కోసం విశ్వసనీయమైన, విధ్వంసం చేయని సాధనాలనే ఉపయోగించండి.
క్రింద ఉన్న బోధనా కోడ్ భాగాలన్నింటిలో ఈ అనుమతి తనిఖీలు ఉండవు; రక్షణలేని కోడ్ భాగాన్ని నకలు చేయకుండా
లింక్ చేసిన పూర్తి పరిష్కారాలనే ఉపయోగించండి.
ప్రాంప్ట్‌లు, సాధన నిర్వచనాలు, అలాగే కొన్ని ఉదాహరణల్లో సాధన ఫలితాలు కూడా మోడల్ ప్రొవైడర్‌కు పంపబడతాయి.
సున్నితమైన డేటాను ఉపయోగించవద్దు; ప్రొవైడర్ నిబంధనలు, ఖర్చులను తనిఖీ చేయండి.

## అవలోకనం

క్లయింట్ సర్వర్ సాధనాలను మోడల్‌కు ఎలా అందిస్తుందో, సూచించిన సాధన
కాల్‌ను ఎలా నిర్వహిస్తుందో తెలుసుకోండి.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు వీటిని చేయగలరు:

- LLMతో క్లయింట్‌ను సృష్టించడం.
- LLMను ఉపయోగించి MCP సర్వర్‌తో నిరంతరాయంగా సంభాషించడం.
- క్లయింట్ వైపు తుది వినియోగదారుకు మెరుగైన అనుభవాన్ని అందించడం.

## విధానం

క్లయింట్ సర్వర్‌తో ఇలా సంభాషిస్తుంది:

1. సర్వర్‌కు కనెక్ట్ అయి, దాని సాధనాలు మరియు ఇన్‌పుట్ స్కీమాలను జాబితా చేయండి.
1. వినియోగదారు అభ్యర్థనను, సాధన నిర్వచనాలను మోడల్‌కు పంపండి.
1. మోడల్ సాధన కాల్‌ను సూచిస్తే, ఆ కాల్‌ను సర్వర్‌కు పంపండి.
1. సర్వర్ అందించిన ఫలితాన్ని పరిశీలించండి.

## అభ్యాసం: LLMతో క్లయింట్‌ను సృష్టించడం

ఈ అభ్యాసంలో, మా క్లయింట్‌కు LLMను జోడించడం నేర్చుకుంటాము.
ఒక భాషను ఎంచుకుని, డిపెండెన్సీలు,
కమాండ్‌లు, ఆశించిన ప్రవర్తన, సమస్య పరిష్కారం కోసం దానికి లింక్ చేసిన పరిష్కార మార్గదర్శిని అనుసరించండి. కోడ్ స్నిపెట్‌లు
ప్రతి దశను వివరిస్తాయి; అవన్నీ విడిగా నడిచే ప్రోగ్రామ్‌లు కావు.

### మీ మోడల్ ప్రొవైడర్‌ను కాన్ఫిగర్ చేయండి

TypeScript, .NET, Rust ఉదాహరణలు Microsoft Foundryను ఉపయోగిస్తాయి.
[Python ఉదాహరణ](./solution/python/README.md) OpenAIకి అనుకూలమైన ప్రొవైడర్‌ను ఉపయోగిస్తుంది
మరియు దిగువ Java ఉదాహరణ MiniMaxను ఉపయోగిస్తుంది. మీరు ఎంచుకున్న భాషకు అవసరమైన ప్రొవైడర్‌ను మాత్రమే కాన్ఫిగర్ చేయండి.
మీరు ఎంచుకున్న భాషకు అవసరమైన ప్రొవైడర్‌ను మాత్రమే కాన్ఫిగర్ చేయండి.

TypeScript, .NET లేదా Rust కోసం, Microsoft Foundry వనరును సృష్టించి,
దీనివంటి క్రియాశీల మోడల్‌ను డిప్లాయ్ చేసి `gpt-5.1`ఈ ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను సెట్ చేయండి:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API కాల్‌లలో డిప్లాయ్‌మెంట్ పేరును ఉపయోగించండి. ఇది ఆధారమైన మోడల్ పేరుకు భిన్నంగా ఉండవచ్చు
మోడల్ పేరుకు. మోడల్‌ను ఎంచుకునే ముందు
[Microsoft Foundry మోడల్ రిటైర్మెంట్ షెడ్యూల్‌ను](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
సమీక్షించండి.

GitHub Models జూలై 30, 2026న నిలిపివేయబడింది.

### -1- సర్వర్‌కు కనెక్ట్ అవ్వండి

ముందుగా మా క్లయింట్‌ను సృష్టిద్దాం:

#### TypeScript

దీనిని ఉపయోగించండి [నడపగల TypeScript పరిష్కారాన్ని](solution/typescript/README.md) Node.js 26.14.0తో. ఇది ఉపయోగించేది `@modelcontextprotocol/client@2.4.0` మరియు ఆధునిక డిస్కవరీని నిర్దేశిస్తుంది:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ఇన్‌స్టాల్ చేయడానికి [Python పరిష్కార మార్గదర్శిని](./solution/python/README.md) ఉపయోగించండి
డిపెండెన్సీలను, ప్రొవైడర్‌ను కాన్ఫిగర్ చేసి, పూర్తి క్లయింట్‌ను నడపండి.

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

ముందరి కోడ్‌లో మేము:

- MCP కోసం అవసరమైన లైబ్రరీలను దిగుమతి చేసుకున్నాము
- ఒక క్లయింట్‌ను సృష్టించాము

#### .NET

దీనిని ఉపయోగించండి [.NET పరిష్కార మార్గదర్శినిని](./solution/dotnet/README.md) ఉదాహరణను నడిపే ముందు సర్వర్, క్లయింట్‌లను
బిల్డ్ చేయడానికి.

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

వివరించిన విధంగా calculator సర్వర్‌ను ప్రారంభించండి
[Java పరిష్కార మార్గదర్శినిలో](./solution/java/README.md).

ముందుగా, మీ `pom.xml` ఫైల్‌కు LangChain4j డిపెండెన్సీలను జోడించాలి. MCP ఇంటిగ్రేషన్, OpenAIకి అనుకూలమైన MiniMax APIని ప్రారంభించడానికి ఈ డిపెండెన్సీలను జోడించండి:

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

మీ MiniMax API కీని, అవసరమైతే ఎండ్‌పాయింట్ మరియు మోడల్‌ను సెట్ చేయండి.
డిఫాల్ట్ మోడల్ `MiniMax-M3.1-Flash`; ఇతర `MiniMax-M3` ప్రస్తుత మోడల్ కోసం
స్పష్టంగా పేర్కొన్న పాత లేదా అనుకూల `MINIMAX_MODEL_ID` విలువలు
మార్పుల్లేకుండా పంపబడతాయి; అందుబాటు మీ ఎండ్‌పాయింట్‌పై ఆధారపడి ఉంటుంది. ఒకవేళ `OPENAI_BASE_URL`
సెట్ చేయకపోతే, `MINIMAX_REGION` దీనికి మద్దతు ఉంటుంది `global_en` మరియు `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

ప్రాంతం ఆధారంగా ఎండ్‌పాయింట్‌ను ఎంచుకోవడానికి, దీన్ని వదిలేయండి `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

తర్వాత మీ Java క్లయింట్ తరగతిని సృష్టించండి:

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

ముందరి కోడ్‌లో మేము:

- **LangChain4j డిపెండెన్సీలను జోడించాము**: MCP ఇంటిగ్రేషన్, OpenAIకి అనుకూలమైన MiniMax API కోసం అవసరం
- **LangChain4j లైబ్రరీలను దిగుమతి చేసుకున్నాము**: MCP ఇంటిగ్రేషన్, OpenAI చాట్ మోడల్ కార్యాచరణ కోసం
- **ఒక `ChatModel`**: MiniMax API కీ, ఎండ్‌పాయింట్, మద్దతు ఉన్న మోడల్ IDతో MiniMaxను ఉపయోగించేలా కాన్ఫిగర్ చేశాము
- **HTTP ట్రాన్స్‌పోర్ట్‌ను సెటప్ చేశాము**: MCP సర్వర్‌కు కనెక్ట్ కావడానికి `http://127.0.0.1:8080/mcp` Streamable HTTPను ఉపయోగించి.
- **ఒక MCP క్లయింట్‌ను సృష్టించాము**: ఇది సర్వర్‌తో సంభాషణను నిర్వహిస్తుంది
- **LangChain4jలోని అంతర్నిర్మిత MCP మద్దతును ఉపయోగించాము**: ఇది LLMలు, MCP సర్వర్‌ల మధ్య ఇంటిగ్రేషన్‌ను సులభతరం చేస్తుంది

#### Rust

చేర్చిన [Rust పరిష్కారం](./solution/rust/README.md) ప్రారంభిస్తుంది
[మొదటి సర్వర్ Rust నమూనాను](../01-first-server/solution/rust/README.md) చైల్డ్ ప్రాసెస్‌గా. దాని ప్రాజెక్ట్‌లో ఇప్పటికే ఈ డిపెండెన్సీలు ఉన్నాయి:
చైల్డ్ ప్రాసెస్‌గా. దాని ప్రాజెక్ట్‌లో ఇప్పటికే ఈ డిపెండెన్సీలు ఉన్నాయి:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI కోసం అధికారిక Rust లైబ్రరీ లేదు; అయితే, `async-openai` క్రేట్ అనేది [కమ్యూనిటీ నిర్వహించే లైబ్రరీ](https://docs.rs/async-openai/latest/async_openai/) దీనిని సాధారణంగా ఉపయోగిస్తారు.

తెరవండి `src/main.rs` ఫైల్‌లోని కంటెంట్‌ను తొలగించి, ఈ కోడ్‌తో భర్తీ చేయండి:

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

ఈ కోడ్ MCP సర్వర్‌కు, LLM పరస్పర చర్యల కోసం
Microsoft Foundry మోడల్ డిప్లాయ్‌మెంట్‌కు కనెక్ట్ అయ్యే Rust అప్లికేషన్‌ను సెటప్ చేస్తుంది.

> [!IMPORTANT]
> సెట్ చేయండి `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`మరియు
> `AZURE_OPENAI_DEPLOYMENT` అప్లికేషన్‌ను నడిపే ముందు.

బాగుంది, ఇప్పుడు తదుపరి దశగా సర్వర్ సామర్థ్యాలను జాబితా చేద్దాం.

### -2- సర్వర్ సామర్థ్యాలను జాబితా చేయండి

ఇప్పుడు సర్వర్‌కు కనెక్ట్ అయి, దాని సామర్థ్యాలను అడుగుదాం:

#### TypeScript

పూర్తి సాధన స్కీమాలను పొందండి. వాటి `properties` ను మాత్రమే మోడల్‌కు పంపవద్దు:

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

మేము జోడించినవి ఇవి:

- వనరులు, సాధనాలను జాబితా చేసి, వాటిని ముద్రించాము. సాధనాల కోసం, మేము వీటినీ జాబితా చేస్తాము `input_schema` (MCP ప్రోటోకాల్‌లో సాధనం యొక్క `inputSchema` ను) తర్వాత ఉపయోగిస్తాము.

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

ముందరి కోడ్‌లో మేము:

- MCP సర్వర్‌లో అందుబాటులో ఉన్న సాధనాలను జాబితా చేశాము
- ప్రతి సాధనానికి పేరు, వివరణ, దాని స్కీమాను జాబితా చేశాము. కొద్దిసేపట్లో సాధనాలను కాల్ చేయడానికి ఆ స్కీమాను ఉపయోగిస్తాము.

#### Java

ఈ బోధనా కోడ్ భాగం అనుమతి అడగదు. అయితే,
[Java పరిష్కారం](./solution/java/README.md) ప్రొవైడర్‌ను చుట్టి, మోడల్ సూచించిన సాధనాన్ని అమలు చేయడానికి ముందు
అనుమతి కోరేలా చేస్తుంది.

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

ముందరి కోడ్‌లో మేము:

- ఒక `McpToolProvider` ను సృష్టించాము; ఇది MCP సర్వర్‌లోని అన్ని సాధనాలను స్వయంచాలకంగా కనుగొని నమోదు చేస్తుంది
- సాధన ప్రొవైడర్, MCP సాధన స్కీమాలు మరియు LangChain4j సాధన ఫార్మాట్ మధ్య మార్పిడిని అంతర్గతంగా నిర్వహిస్తుంది
- ఈ విధానం చేతితో సాధనాలను జాబితా చేసి, మార్చే ప్రక్రియను దాచిపెడుతుంది

#### Rust

MCP సర్వర్ నుంచి సాధనాలను పొందడానికి `list_tools` పద్ధతిని ఉపయోగిస్తారు. మీ `main` ఫంక్షన్‌లో, MCP క్లయింట్‌ను సెటప్ చేసిన తర్వాత, ఈ కోడ్‌ను జోడించండి:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- సర్వర్ సామర్థ్యాలను LLM సాధనాలుగా మార్చండి

సర్వర్ సామర్థ్యాలను జాబితా చేసిన తర్వాతి దశ, వాటిని LLM అర్థం చేసుకునే ఫార్మాట్‌లోకి మార్చడం. అలా చేసిన తర్వాత, ఈ సామర్థ్యాలను LLMಗೆ సాధనాలుగా అందించవచ్చు.

#### TypeScript

పూర్తి MCP `inputSchema` ను మోడల్ ఫంక్షన్ యొక్క `parameters`గా పంపండి. అలాగే, `type`, `properties`, `required`మరియు ఏవైనా లోపలి పరిమితులను యథాతథంగా ఉంచండి:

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

1. ముందుగా, ఈ కన్వర్టర్ ఫంక్షన్‌ను సృష్టిద్దాం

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

    పై ఫంక్షన్‌లో `convert_to_llm_tools` MCP సాధన ప్రతిస్పందనను తీసుకుని, LLM అర్థం చేసుకోగల ఫార్మాట్‌లోకి మారుస్తాము.

2. తర్వాత, ఈ ఫంక్షన్‌ను ఉపయోగించుకునేలా మా క్లయింట్ కోడ్‌ను ఇలా అప్‌డేట్ చేద్దాం:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ఇక్కడ, మేము ఒక కాల్‌ను జోడిస్తున్నాము `convert_to_llm_tool` MCP సాధన ప్రతిస్పందనను, తర్వాత LLMకు అందించగల రూపంలోకి మార్చడానికి.

#### .NET

1. MCP సాధన ప్రతిస్పందనను, LLM అర్థం చేసుకోగల రూపంలోకి మార్చే కోడ్‌ను జోడిద్దాం

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

ముందరి కోడ్‌లో మేము:

- ఒక ఫంక్షన్‌ను సృష్టించాము `ConvertFrom` ఇది పేరు, వివరణ, ఇన్‌పుట్ స్కీమాను తీసుకుంటుంది.
- ఒక OpenAI `ChatTool` ను MCP సాధనం యొక్క JSON స్కీమా నుంచి సృష్టించాము.

2. ఈ ఫంక్షన్‌ను ఉపయోగించుకునేలా ఇప్పటికే ఉన్న కోడ్‌ను ఎలా అప్‌డేట్ చేయవచ్చో చూద్దాం:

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

ముందరి కోడ్‌లో మేము:

- MCP సాధన ప్రతిస్పందనను LLM సాధనంగా మార్చేలా ఫంక్షన్‌ను అప్‌డేట్ చేయండి. జోడించిన కోడ్‌ను చూద్దాం:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

పూర్తి `Tool.JsonSchema` ను `ConvertFrom`కు పంపండి; అందులో `type`, `properties`మరియు `required`కూడా ఉంటాయి. కేవలం `properties` ను మాత్రమే పంపితే ధ్రువీకరణ పరిమితులు కోల్పోతారు. స్థానిక మోడల్ ఫిక్చర్ ఈ పూర్తి స్కీమాను ధ్రువీకరిస్తుంది.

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

ముందరి కోడ్‌లో మేము:

- ఒక సరళమైన `Bot` సహజ భాషా పరస్పర చర్యల కోసం ఇంటర్‌ఫేస్‌ను నిర్వచించాము
- LangChain4j యొక్క `AiServices` ను ఉపయోగించి LLMను MCP సాధన ప్రొవైడర్‌తో స్వయంచాలకంగా అనుసంధానించాము
- ఫ్రేమ్‌వర్క్ తెరవెనుక సాధన స్కీమా మార్పిడి, ఫంక్షన్ కాలింగ్‌ను స్వయంచాలకంగా నిర్వహిస్తుంది
- ఈ విధానం చేతితో సాధన మార్పిడి చేయాల్సిన అవసరాన్ని తొలగిస్తుంది — MCP సాధనాలను LLMకు అనుకూలమైన ఫార్మాట్‌లోకి మార్చే సంక్లిష్టతనంతా LangChain4j నిర్వహిస్తుంది

#### Rust

MCP సాధన ప్రతిస్పందనను LLM అర్థం చేసుకోగల ఫార్మాట్‌లోకి మార్చడానికి, సాధనాల జాబితాను ఫార్మాట్ చేసే సహాయక ఫంక్షన్‌ను జోడిస్తాము. మీ `main.rs` ఫైల్‌లోని `main` ఫంక్షన్‌కు దిగువన ఈ కోడ్‌ను జోడించండి. LLMకు అభ్యర్థనలు పంపేటప్పుడు దీన్ని పిలుస్తాము:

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

బాగుంది, వినియోగదారు అభ్యర్థనలను నిర్వహించే ఏర్పాట్లు ఇంకా చేయలేదు; కాబట్టి తర్వాత దానిపై దృష్టి పెడదాం.

### -4- వినియోగదారు ప్రాంప్ట్ అభ్యర్థనను నిర్వహించండి

కోడ్‌లోని ఈ భాగంలో, వినియోగదారు అభ్యర్థనలను నిర్వహిస్తాము.

#### TypeScript

ది [TypeScript పరిష్కారం](./solution/typescript/README.md) ధ్రువీకరించి, అనుమతి కోరుతుంది
మోడల్ అందించిన ఆర్గ్యుమెంట్‌ల కోసం. అయితే, ఈ బోధనా కోడ్ భాగం
సాధనాలను స్వయంచాలకంగా కాల్ చేస్తుంది; దుష్ప్రభావాలు కలిగించే సాధనాలతో దీన్ని ఉపయోగించవద్దు. స్థానిక మోడల్ ఫిక్చర్ కోసం
`npm test` ను నడపండి; ప్రత్యక్ష Azure OpenAI కాల్‌లకు
ఆ పరీక్షలో లేని ఆధారాలు అవసరం.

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

1. LLMను కాల్ చేయడానికి అవసరమైన కొన్ని దిగుమతులను జోడిద్దాం

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. తర్వాత, LLMను కాల్ చేసే ఫంక్షన్‌ను జోడిద్దాం. ఈ బోధనా కోడ్ భాగం
    కాల్‌లను స్వయంచాలకంగా అమలు చేస్తుంది;
    [Python పరిష్కారం](./solution/python/README.md) అయితే అనుమతి కోరుతుంది.
    ఈ ఉదాహరణ ఉపయోగించేది
    క్రియాశీల `gpt-5.1` మోడల్. తనిఖీ చేయండి
    [మీ అప్లికేషన్ కోసం మోడల్‌ను ఎంచుకునేటప్పుడు Microsoft Foundry మోడల్ రిటైర్మెంట్ షెడ్యూల్‌ను](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    మోడల్‌ను ఎంచుకునేటప్పుడు Microsoft Foundry మోడల్ రిటైర్మెంట్ షెడ్యూల్‌ను తనిఖీ చేయండి.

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

    ముందరి కోడ్‌లో మేము:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. చివరి దశగా, మన ప్రధాన కోడ్‌ను అప్‌డేట్ చేద్దాం:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    అంతే, ఇదే చివరి దశ. పైనున్న కోడ్‌లో మనం:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

కింది బోధనా కోడ్ భాగాలు, సూచించిన టూల్స్‌ను అనుమతి లేకుండానే అమలు చేస్తాయి.
అమలు చేయడానికి ముందు [.NET పరిష్కారాన్ని](./solution/dotnet/README.md) టూల్ పేరు మరియు ఆర్గ్యుమెంట్‌లను సమీక్షించి ఆమోదించడానికి
ఉపయోగించండి.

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

    ముందున్న కోడ్‌లో మనం:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. చివరిగా, ఒక ఫంక్షన్‌ను పిలవాలని LLM భావిస్తుందో లేదో చూద్దాం:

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

    ముందున్న కోడ్‌లో మనం:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

పూర్తి కోడ్ ఇదిగో:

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

ముందున్న కోడ్‌లో మనం:

- MCP సర్వర్ టూల్స్‌తో సంభాషించడానికి సరళమైన సహజ భాషా ప్రాంప్ట్‌లను ఉపయోగించాం
- LangChain4j ఫ్రేమ్‌వర్క్ స్వయంచాలకంగా నిర్వహించేవి:
  - అవసరమైనప్పుడు వినియోగదారు ప్రాంప్ట్‌లను టూల్ కాల్‌లుగా మార్చడం
  - LLM నిర్ణయం ఆధారంగా తగిన MCP టూల్స్‌ను పిలవడం
  - LLM మరియు MCP సర్వర్ మధ్య సంభాషణ ప్రవాహాన్ని నిర్వహించడం
- ఈ `bot.chat()` మెథడ్, MCP టూల్ అమలుల ఫలితాలను కలిగి ఉండే సహజ భాషా ప్రతిస్పందనలను అందిస్తుంది
- ఈ విధానం వినియోగదారులకు సులభమైన అనుభవాన్ని అందిస్తుంది; అంతర్లీన MCP అమలు గురించి వారు తెలుసుకోవాల్సిన అవసరం ఉండదు

పూర్తి క్లయింట్ కోసం, `Bot` ఇంటర్‌ఫేస్‌తో సహా,
[Java పరిష్కార మార్గదర్శిని](./solution/java/README.md).

#### చూడండి

ఇక్కడే ఎక్కువ పని జరుగుతుంది. మొదట వినియోగదారు ప్రాంప్ట్‌తో LLM‌ను పిలిచి, ఏవైనా టూల్స్‌ను పిలవాల్సి ఉందో తెలుసుకోవడానికి ప్రతిస్పందనను ప్రాసెస్ చేస్తాం. అవసరమైతే, ఆ టూల్స్‌ను పిలిచి, ఇక టూల్ కాల్స్ అవసరం లేకుండా తుది ప్రతిస్పందన వచ్చే వరకు LLM‌తో సంభాషణను కొనసాగిస్తాం.

కింది బోధనా కోడ్ భాగం, సూచించిన టూల్స్‌ను అనుమతి లేకుండానే అమలు చేస్తుంది.
అమలు చేయడానికి ముందు [Rust పరిష్కారాన్ని](./solution/rust/README.md) టూల్ పేరు మరియు ఆర్గ్యుమెంట్‌లను సమీక్షించి ఆమోదించడానికి
ఉపయోగించండి.

మనం LLM‌కు అనేక అభ్యర్థనలు చేయబోతున్నాం. కాబట్టి LLM కాల్‌ను నిర్వహించే ఫంక్షన్‌ను నిర్వచిద్దాం. కింది ఫంక్షన్‌ను మీ `main.rs` ఫైల్‌కు జోడించండి:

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

ఈ ఫంక్షన్ LLM క్లయింట్‌ను, సందేశాల జాబితాను (వినియోగదారు ప్రాంప్ట్‌తో సహా)మరియు MCP సర్వర్ నుంచి వచ్చిన టూల్స్‌ను తీసుకుని, LLM‌కు అభ్యర్థనను పంపి, ప్రతిస్పందనను తిరిగి ఇస్తుంది.

LLM నుంచి వచ్చే ప్రతిస్పందనలో `choices`ల శ్రేణి ఉంటుంది. ఏవైనా `tool_calls` ఉన్నాయో లేదో తెలుసుకోవడానికి ఫలితాన్ని ప్రాసెస్ చేయాలి. దీనివల్ల నిర్దిష్ట టూల్‌ను ఆర్గ్యుమెంట్‌లతో పిలవాలని LLM కోరుతోందో లేదో తెలుస్తుంది. LLM ప్రతిస్పందనను నిర్వహించే ఫంక్షన్‌ను నిర్వచించడానికి కింది కోడ్‌ను మీ `main.rs` ఫైల్ చివరికి జోడించండి:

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

ఏవైనా `tool_calls` ఉంటే, అది టూల్ సమాచారాన్ని వెలికితీసి, టూల్ అభ్యర్థనతో MCP సర్వర్‌ను పిలుస్తుంది; ఆపై ఫలితాలను సంభాషణ సందేశాలకు జోడిస్తుంది. తర్వాత LLM‌తో సంభాషణను కొనసాగిస్తుంది; అసిస్టెంట్ ప్రతిస్పందన మరియు టూల్ కాల్ ఫలితాలతో సందేశాలు నవీకరించబడతాయి.

MCP కాల్స్ కోసం LLM తిరిగి ఇచ్చే టూల్ కాల్ సమాచారాన్ని వెలికితీయడానికి, కాల్ చేయడానికి అవసరమైన మొత్తం సమాచారాన్ని సేకరించే మరో హెల్పర్ ఫంక్షన్‌ను జోడిద్దాం. కింది కోడ్‌ను మీ `main.rs` ఫైల్ చివరికి జోడించండి:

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

అన్ని భాగాలు సిద్ధంగా ఉన్నాయి కాబట్టి, ఇప్పుడు ప్రారంభ వినియోగదారు ప్రాంప్ట్‌ను నిర్వహించి LLM‌ను పిలవవచ్చు. మీ `main` ఫంక్షన్‌లో కింది కోడ్‌ను చేర్చండి:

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

ఇది రెండు సంఖ్యల మొత్తాన్ని అడిగే ప్రారంభ వినియోగదారు ప్రాంప్ట్‌తో LLM‌ను ప్రశ్నించి, టూల్ కాల్స్‌ను డైనమిక్‌గా నిర్వహించేందుకు ప్రతిస్పందనను ప్రాసెస్ చేస్తుంది.

చాలా బాగుంది, మీరు సాధించారు!

## అసైన్‌మెంట్

వ్యాయామంలోని కోడ్‌ను తీసుకుని, మరికొన్ని టూల్స్‌తో సర్వర్‌ను విస్తరించండి. ఆ తర్వాత వ్యాయామంలో చేసినట్లుగా LLM‌తో క్లయింట్‌ను రూపొందించి, మీ సర్వర్ టూల్స్ అన్నీ డైనమిక్‌గా పిలవబడుతున్నాయో లేదో నిర్ధారించడానికి విభిన్న ప్రాంప్ట్‌లతో పరీక్షించండి. ఈ విధంగా క్లయింట్‌ను రూపొందిస్తే, ఖచ్చితమైన క్లయింట్ ఆదేశాలకు బదులుగా ప్రాంప్ట్‌లను ఉపయోగించగలిగే వినియోగదారులకు మంచి అనుభవం లభిస్తుంది; MCP సర్వర్ పిలవబడుతోందని కూడా వారికి తెలియదు.

## పరిష్కారం

[పరిష్కారం](./solution/README.md)

## ముఖ్యాంశాలు

- మీ క్లయింట్‌కు LLM‌ను జోడించడం వల్ల వినియోగదారులు MCP సర్వర్‌లతో మెరుగ్గా సంభాషించగలరు.
- MCP సర్వర్ ప్రతిస్పందనను LLM అర్థం చేసుకోగలిగే రూపంలోకి మార్చాలి.

## మీ అవగాహనను పరీక్షించుకోండి

మోడల్ నేరుగా MCP టూల్‌ను అమలు చేస్తుందా? లేదు. క్లయింట్
మోడల్ ఎంచుకున్న టూల్‌ను స్వీకరించి సర్వర్‌ను పిలుస్తుంది. కొన్ని క్లయింట్లు ఫలితాన్ని
మోడల్‌కు తిరిగి ఇస్తాయి; TypeScript మరియు .NET ఉదాహరణల్లో మాత్రం దాన్ని ప్రింట్ చేస్తాయి.

## నమూనాలు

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